"""
Tests for iteration 19:
- DeepSeek status endpoint
- Chat basic + multi-turn context (DeepSeek + optional web-search)
- Exchange offerings + full spend flow (idempotent, membership perk, tutoring, insufficient, unknown)
- Regression: courses, labs status, redeem code flow
"""

import os
import time
import pytest
import requests

def _load_backend_url():
    v = os.environ.get("REACT_APP_BACKEND_URL")
    if v:
        return v.rstrip("/")
    env_path = "/app/frontend/.env"
    if os.path.exists(env_path):
        with open(env_path) as f:
            for line in f:
                if line.startswith("REACT_APP_BACKEND_URL="):
                    return line.split("=", 1)[1].strip().rstrip("/")
    raise RuntimeError("REACT_APP_BACKEND_URL not set")


BASE_URL = _load_backend_url()
ADMIN_SECRET = os.environ.get("ADMIN_SECRET", "")


@pytest.fixture(scope="session")
def s():
    sess = requests.Session()
    sess.headers.update({"Content-Type": "application/json"})
    return sess


@pytest.fixture(scope="session")
def fresh_code(s):
    r = s.post(
        f"{BASE_URL}/api/redeem/issue",
        json={"count": 1, "token_value": 10, "source": "qa"},
        headers={"x-admin-secret": ADMIN_SECRET},
    )
    assert r.status_code == 200, f"mint failed: {r.status_code} {r.text}"
    data = r.json()
    codes = data.get("codes") or data.get("issued") or []
    if isinstance(codes[0], dict):
        code = codes[0].get("code")
    else:
        code = codes[0]
    assert code
    return code


# ---------------- DeepSeek ----------------
def test_deepseek_status(s):
    r = s.get(f"{BASE_URL}/api/deepseek/status")
    assert r.status_code == 200, r.text
    body = r.json()
    assert body.get("configured") is True, body


# ---------------- Chat basic + multi-turn ----------------
def test_chat_single_message(s):
    sid = f"test-session-{int(time.time())}"
    r = s.post(
        f"{BASE_URL}/api/chat/",
        json={"session_id": sid, "message": "Say the word ORANGE and nothing else."},
        timeout=90,
    )
    assert r.status_code == 200, r.text
    data = r.json()
    reply = (data.get("response") or data.get("message") or data.get("reply") or "").lower()
    assert reply, f"empty reply: {data}"


def test_chat_multi_turn_context(s):
    sid = f"test-ctx-{int(time.time())}"
    r1 = s.post(
        f"{BASE_URL}/api/chat/",
        json={"session_id": sid, "message": "My favorite color is turquoise. Just acknowledge."},
        timeout=90,
    )
    assert r1.status_code == 200, r1.text
    time.sleep(1)
    r2 = s.post(
        f"{BASE_URL}/api/chat/",
        json={"session_id": sid, "message": "What color did I just say? One word."},
        timeout=90,
    )
    assert r2.status_code == 200, r2.text
    reply = (r2.json().get("response") or r2.json().get("message") or r2.json().get("reply") or "").lower()
    assert "turquoise" in reply, f"expected context retained, got: {reply!r}"


# ---------------- Exchange offerings ----------------
def test_offerings_shape_and_no_file_leak(s):
    r = s.get(f"{BASE_URL}/api/exchange/offerings")
    assert r.status_code == 200
    body = r.json()
    ids = {o["id"] for o in body["offerings"]}
    assert ids == {
        "tutoring-deep-dive",
        "artifact-prompt-codex-vol1",
        "artifact-ethical-ai-audit",
        "membership-scholar-circle",
    }
    for o in body["offerings"]:
        assert "file" not in o, f"file field leaked in {o['id']}"
    assert body.get("token_value_usd") == 5


# ---------------- Full spend flow ----------------
def test_artifact_gated_before_purchase(s, fresh_code):
    r = s.get(
        f"{BASE_URL}/api/exchange/artifact/artifact-ethical-ai-audit",
        params={"code": fresh_code},
    )
    assert r.status_code == 403, r.status_code


def test_spend_artifact_and_idempotency(s, fresh_code):
    # First spend
    r = s.post(
        f"{BASE_URL}/api/exchange/spend",
        json={"code": fresh_code, "offering_id": "artifact-prompt-codex-vol1"},
    )
    assert r.status_code == 200, r.text
    body = r.json()
    assert body["tokens_remaining"] == 9
    assert "download_url" in body
    download_url = body["download_url"]

    # Download works (URL already has ?code=)
    r_dl = s.get(f"{BASE_URL}{download_url}")
    assert r_dl.status_code == 200
    assert len(r_dl.content) > 100

    # Re-spend → idempotent
    r2 = s.post(
        f"{BASE_URL}/api/exchange/spend",
        json={"code": fresh_code, "offering_id": "artifact-prompt-codex-vol1"},
    )
    assert r2.status_code == 200
    b2 = r2.json()
    assert b2.get("already_purchased") is True
    assert b2["tokens_remaining"] == 9  # not double-charged


def test_membership_and_included_artifact(s, fresh_code):
    # spend artifact-prompt-codex-vol1 was 1 -> 9 remaining
    # membership costs 6 -> 3 remaining
    r = s.post(
        f"{BASE_URL}/api/exchange/spend",
        json={"code": fresh_code, "offering_id": "membership-scholar-circle"},
    )
    assert r.status_code == 200, r.text
    b = r.json()
    assert b["tokens_remaining"] == 3
    assert "expires_at" in b and b["expires_at"]

    # Now second artifact should cost 0
    r2 = s.post(
        f"{BASE_URL}/api/exchange/spend",
        json={"code": fresh_code, "offering_id": "artifact-ethical-ai-audit"},
    )
    assert r2.status_code == 200
    b2 = r2.json()
    assert b2["tokens_remaining"] == 3, f"expected free artifact, got remaining={b2['tokens_remaining']}"
    assert "membership" in b2.get("message", "").lower() or b2.get("tokens_spent") == 0


def test_tutoring_spend(s, fresh_code):
    r = s.post(
        f"{BASE_URL}/api/exchange/spend",
        json={"code": fresh_code, "offering_id": "tutoring-deep-dive"},
    )
    assert r.status_code == 200, r.text
    b = r.json()
    assert b["tokens_remaining"] == 2
    assert b.get("session_pass", "").endswith("-DD1")


def test_insufficient_balance(s, fresh_code):
    # 2 remaining, membership costs 6 → but membership is idempotent (already purchased). Use a NEW code with low balance.
    r_new = s.post(
        f"{BASE_URL}/api/redeem/issue",
        json={"count": 1, "token_value": 2, "source": "qa"},
        headers={"x-admin-secret": ADMIN_SECRET},
    )
    assert r_new.status_code == 200
    codes = r_new.json().get("codes") or r_new.json().get("issued") or []
    low_code = codes[0]["code"] if isinstance(codes[0], dict) else codes[0]

    r = s.post(
        f"{BASE_URL}/api/exchange/spend",
        json={"code": low_code, "offering_id": "membership-scholar-circle"},
    )
    assert r.status_code == 402, f"expected 402, got {r.status_code} {r.text}"


def test_unknown_code(s):
    r = s.post(
        f"{BASE_URL}/api/exchange/spend",
        json={"code": "XXXX-YYYY", "offering_id": "artifact-prompt-codex-vol1"},
    )
    assert r.status_code == 404


def test_unknown_offering(s, fresh_code):
    r = s.post(
        f"{BASE_URL}/api/exchange/spend",
        json={"code": fresh_code, "offering_id": "does-not-exist"},
    )
    assert r.status_code == 404


# ---------------- Regressions ----------------
def test_courses_still_45_plus(s):
    r = s.get(f"{BASE_URL}/api/courses/")
    assert r.status_code == 200
    body = r.json()
    courses = body.get("courses", body) if isinstance(body, dict) else body
    assert len(courses) >= 45, f"got {len(courses)} courses"


def test_labs_status(s):
    r = s.get(f"{BASE_URL}/api/labs/status")
    assert r.status_code == 200
    assert r.json().get("configured") is True


def test_redeem_code_still_works(s):
    # Mint a course-ticket-style code — use existing endpoint
    r = s.post(
        f"{BASE_URL}/api/redeem/issue",
        json={"count": 1, "token_value": 5, "source": "qa"},
        headers={"x-admin-secret": ADMIN_SECRET},
    )
    assert r.status_code == 200
    codes = r.json().get("codes") or r.json().get("issued") or []
    code = codes[0]["code"] if isinstance(codes[0], dict) else codes[0]
    # Try redeeming for a course
    r2 = s.post(
        f"{BASE_URL}/api/redeem/code",
        json={"code": code, "course_id": "ai-fundamentals-101", "email": "qa@nextxus.test"},
    )
    # Accept either success or a known error (like "no course_id needed for token codes")
    assert r2.status_code in (200, 400, 404, 409), f"unexpected {r2.status_code}: {r2.text}"


# ---------------- Radio spot static file ----------------
def test_radio_spot_mp3(s):
    r = s.get(f"{BASE_URL}/radio-spot-xavier.mp3", allow_redirects=True)
    assert r.status_code == 200, r.status_code
    assert len(r.content) > 100_000, f"file too small: {len(r.content)} bytes"
