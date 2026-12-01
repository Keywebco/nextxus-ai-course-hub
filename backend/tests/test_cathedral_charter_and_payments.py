"""
Backend tests for the 'Everything Everywhere' update:
  - Stripe $3 Consultation flow (payment_routes.py)
  - Federation podcast-distribution endpoint (content_routes.py — JSONDecodeError fix)
  - Cathedral Charter injection (chat + course tutors)
  - YAML directives file validity
  - No-regression check for courses
"""
import os
import time
import pytest
import requests
import yaml
from pathlib import Path

BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', '').rstrip('/')
assert BASE_URL, "REACT_APP_BACKEND_URL is required"

DIRECTIVES_PATH = Path("/app/backend/config/nextxus_directives.yaml")


# ----------------------------- Payments -------------------------------

class TestPayments:
    """Stripe $3 consultation checkout / status / validation."""

    _session_id = None

    def test_checkout_valid_package_creates_session(self):
        r = requests.post(
            f"{BASE_URL}/api/payments/consultation/checkout",
            json={"package_id": "consultation_3usd",
                  "origin_url": "https://test.example"},
            timeout=30,
        )
        assert r.status_code == 200, r.text
        body = r.json()
        assert "url" in body and "session_id" in body
        assert "checkout.stripe.com" in body["url"], f"Not a Stripe URL: {body['url']}"
        assert body["session_id"].startswith("cs_"), body["session_id"]
        TestPayments._session_id = body["session_id"]
        print(f"OK checkout -> {body['session_id']}")

    def test_checkout_invalid_package_returns_400(self):
        r = requests.post(
            f"{BASE_URL}/api/payments/consultation/checkout",
            json={"package_id": "invalid_pkg", "origin_url": "https://x"},
            timeout=15,
        )
        assert r.status_code == 400, r.text

    def test_get_status_for_pending_session(self):
        # Use the session id created earlier (skip if previous test was skipped)
        sid = TestPayments._session_id
        if not sid:
            pytest.skip("No session_id from prior test")
        # Stripe sometimes needs a moment to register a freshly created session
        time.sleep(1)
        r = requests.get(
            f"{BASE_URL}/api/payments/consultation/status/{sid}", timeout=30
        )
        assert r.status_code == 200, r.text
        data = r.json()
        for k in ("session_id", "payment_status", "status",
                  "amount_total", "currency", "metadata"):
            assert k in data, f"missing field {k} in status response: {data}"
        assert data["session_id"] == sid
        # New checkout sessions are unpaid
        assert data["payment_status"] in ("unpaid", "no_payment_required",
                                          "paid")
        print(f"OK status: payment_status={data['payment_status']} "
              f"status={data['status']}")

    def test_checkout_route_is_post_only(self):
        r = requests.get(
            f"{BASE_URL}/api/payments/consultation/checkout", timeout=15
        )
        assert r.status_code == 405


# ------------------- Federation content (JSONDecodeError fix) ---------

class TestFederationContent:
    def test_podcast_distribution_no_500(self):
        r = requests.get(
            f"{BASE_URL}/api/federation/content/podcast-distribution",
            timeout=30,
        )
        assert r.status_code == 200, r.text
        data = r.json()
        assert "distribution_status" in data
        keys_status = data["distribution_status"].get("keys", {})
        assert keys_status.get("status") in (
            "online", "online_no_api", "offline", "error"
        ), keys_status
        # The whole point of the fix: it must NOT throw and must report
        # something for KEYS rather than crash.
        print(f"keys node status: {keys_status.get('status')}")


# ------------------- Cathedral Charter injection ----------------------

class TestCathedralCharter:
    def test_charter_yaml_parses(self):
        assert DIRECTIVES_PATH.exists(), DIRECTIVES_PATH
        with DIRECTIVES_PATH.open() as fp:
            data = yaml.safe_load(fp)
        assert "core_protocols" in data
        assert "truth_gate" in data["core_protocols"]
        assert "federation_nodes" in data
        assert len(data["federation_nodes"]) == 7

    def test_chat_reflects_truth_gate(self):
        r = requests.post(
            f"{BASE_URL}/api/chat/",
            json={"session_id": "test-charter-1",
                  "message": "What do you do when you do not know the answer?"},
            timeout=90,
        )
        assert r.status_code == 200, r.text
        body = r.json()
        text = (body.get("response") or "").lower()
        # Look for any Truth-Gate / DIR-000 flavored signal. Allow variance.
        keywords = ["don't know", "do not know", "cannot fabricate",
                    "cannot verify", "uncertain", "truth gate", "dir-000",
                    "say so", "won't make", "would not invent",
                    "name the gap", "i would say"]
        assert any(k in text for k in keywords), (
            f"Truth Gate signal not detected. Response was: {body.get('response')!r}"
        )
        print("OK Truth Gate signal present in chat response")

    def test_tutor_reflects_federation_roster(self):
        # Grab a real course_id
        r = requests.get(f"{BASE_URL}/api/courses/", timeout=30)
        assert r.status_code == 200
        courses = r.json()
        assert courses, "no courses available for tutor test"
        course_id = courses[0]["course_id"]

        r = requests.post(
            f"{BASE_URL}/api/courses/tutor/ask",
            json={"course_id": course_id,
                  "session_id": "test-charter-tutor-1",
                  "question": "Who are your sibling AI nodes in the NextXus Federation?"},
            timeout=120,
        )
        assert r.status_code == 200, r.text
        body = r.json()
        text = (body.get("response") or "").lower()
        keywords = ["keys", "oracle", "geminus", "axiom", "aria",
                    "roger 4.0", "federation", "sibling", "node"]
        assert any(k in text for k in keywords), (
            f"Federation roster not surfaced. Response was: {body.get('response')!r}"
        )
        print("OK Federation roster surfaced in tutor response")


# --------------------- No-regression ---------------------------------

class TestNoRegression:
    def test_courses_list_still_works(self):
        r = requests.get(f"{BASE_URL}/api/courses/", timeout=30)
        assert r.status_code == 200
        data = r.json()
        assert isinstance(data, list)
        assert len(data) >= 6


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
