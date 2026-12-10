"""
Cathedral Edition v1.1 - Full end-to-end backend validation.

Scope: 73 Sacred Directives endpoints, charter/yaml, federation nodes,
Stripe consultation checkout/status/stats, KEYS blogger probe, federation
content podcast-distribution, chat citation discipline, course tutor
charter injection, email service scaffolds, and the NEW Federation Mirror
Status tracking.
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


# =========================== Charter / Directives ============================

class TestCharterAndDirectives:
    def test_charter_endpoint(self):
        r = requests.get(f"{BASE_URL}/api/scholar/charter", timeout=30)
        assert r.status_code == 200, r.text
        body = r.json()
        for k in ("edition", "status", "directive_range",
                  "non_removable_anchors", "charter_text"):
            assert k in body, f"missing {k}"
        txt = body["charter_text"]
        assert "NEXTXUS CATHEDRAL CHARTER" in txt
        assert "DIR-000" in txt
        assert "[DIR-001]" in txt

    def test_directives_list_73(self):
        r = requests.get(f"{BASE_URL}/api/scholar/directives", timeout=30)
        assert r.status_code == 200, r.text
        body = r.json()
        assert "truth_gate" in body and "count" in body and "directives" in body
        assert body["truth_gate"]["id"] == "DIR-000"
        assert body["count"] == 73, body["count"]
        ids = [d["id"] for d in body["directives"]]
        assert len(ids) == 73
        assert ids[0] == "DIR-001"
        assert ids[-1] == "DIR-073"

    def test_directive_dir_073(self):
        r = requests.get(f"{BASE_URL}/api/scholar/directives/DIR-073", timeout=15)
        assert r.status_code == 200, r.text
        body = r.json()
        assert body["id"] == "DIR-073"
        assert body["title"] == "Spark and Lens Covenant"
        assert body.get("text"), "text must be non-empty"

    def test_directive_dir_001(self):
        r = requests.get(f"{BASE_URL}/api/scholar/directives/DIR-001", timeout=15)
        assert r.status_code == 200
        assert r.json()["title"] == "Truth Over Comfort"

    def test_directive_dir_000_truth_gate(self):
        r = requests.get(f"{BASE_URL}/api/scholar/directives/DIR-000", timeout=15)
        assert r.status_code == 200
        assert r.json()["id"] == "DIR-000"

    def test_directive_unknown_404(self):
        r = requests.get(f"{BASE_URL}/api/scholar/directives/DIR-999", timeout=15)
        assert r.status_code == 404

    def test_federation_nodes(self):
        r = requests.get(f"{BASE_URL}/api/scholar/federation/nodes", timeout=15)
        assert r.status_code == 200, r.text
        body = r.json()
        assert body["count"] == 7
        # Verify each of the 7 canonical nodes by name+domain
        node_map = {n["name"].lower(): n["domain"].lower() for n in body["nodes"]}
        expected = {
            "geminus": "nextxus.site",
            "aria": "nextxus.studio",
            "roger 4.0": "nextxus.digital",
            "keys": "nextxus.org",
            "axiom": "nextxus.space",
            "oracle": "nextxus.one",
            "scholar": "nextxus.help",
        }
        for name, dom in expected.items():
            assert name in node_map, f"missing node: {name}; got: {list(node_map.keys())}"
            assert dom in node_map[name], f"{name} domain mismatch: {node_map[name]}"

    def test_rules_endpoint(self):
        r = requests.get(f"{BASE_URL}/api/scholar/rules", timeout=15)
        assert r.status_code == 200, r.text
        body = r.json()
        # Expected 10 rules
        rules = body.get("rules") or body.get("data") or body
        if isinstance(rules, dict) and "rules" in rules:
            rules = rules["rules"]
        assert isinstance(rules, list), f"unexpected shape: {body}"
        assert len(rules) == 10, f"expected 10 rules, got {len(rules)}"

    def test_directives_yaml_endpoint(self):
        r = requests.get(f"{BASE_URL}/api/scholar/directives.yaml", timeout=30)
        assert r.status_code == 200, r.text
        ct = r.headers.get("Content-Type", "").lower()
        assert "yaml" in ct, f"content-type: {ct}"
        body = r.text
        assert body.startswith("# ==") or "core_protocols" in body or "edition" in body
        assert r.headers.get("X-Source-Node", "").lower() == "scholar"
        assert "Cathedral-v1.1" in r.headers.get("X-Charter-Edition", "")
        assert r.headers.get("ETag"), "ETag must be present"


# =========================== Mirror Status ===================================

class TestFederationMirrorStatus:
    def test_mirror_tracking_flow(self):
        # 1. Initial mirror-status
        r1 = requests.get(f"{BASE_URL}/api/scholar/mirror-status", timeout=15)
        assert r1.status_code == 200, r1.text
        before = r1.json()
        # locate oracle and axiom entries
        nodes_before = before.get("nodes") or before.get("mirror_status") or []
        before_map = {n["id"]: n for n in nodes_before} if nodes_before else {}

        # 2. Pull YAML as oracle
        r2 = requests.get(
            f"{BASE_URL}/api/scholar/directives.yaml",
            headers={"X-Federation-Node": "oracle"},
            timeout=15,
        )
        assert r2.status_code == 200

        # 3. Verify oracle now mirrored
        r3 = requests.get(f"{BASE_URL}/api/scholar/mirror-status", timeout=15)
        assert r3.status_code == 200
        after = r3.json()
        nodes_after = after.get("nodes") or after.get("mirror_status") or []
        after_map = {n["id"]: n for n in nodes_after}
        oracle = after_map.get("oracle")
        assert oracle, f"oracle node not found in: {after_map.keys()}"
        assert oracle.get("has_mirrored") is True
        assert oracle.get("pull_count", 0) >= 1

        # 4. Pull YAML with Referer header to mark axiom
        r4 = requests.get(
            f"{BASE_URL}/api/scholar/directives.yaml",
            headers={"Referer": "https://nextxus.space/admin"},
            timeout=15,
        )
        assert r4.status_code == 200

        # 5. Verify axiom mirrored with detection_method = referer_host
        r5 = requests.get(f"{BASE_URL}/api/scholar/mirror-status", timeout=15)
        assert r5.status_code == 200
        nodes_after2 = r5.json().get("nodes") or r5.json().get("mirror_status") or []
        after_map2 = {n["id"]: n for n in nodes_after2}
        axiom = after_map2.get("axiom")
        assert axiom, f"axiom not found in: {after_map2.keys()}"
        assert axiom.get("has_mirrored") is True
        assert axiom.get("detection_method") == "referer_host", axiom


# =========================== Payments =======================================

class TestPayments:
    _session_id = None

    def test_checkout_valid(self):
        r = requests.post(
            f"{BASE_URL}/api/payments/consultation/checkout",
            json={"package_id": "consultation_3usd",
                  "origin_url": "https://test.example"},
            timeout=30,
        )
        assert r.status_code == 200, r.text
        body = r.json()
        assert "checkout.stripe.com" in body["url"]
        assert body["session_id"].startswith("cs_")
        TestPayments._session_id = body["session_id"]

    def test_checkout_invalid(self):
        r = requests.post(
            f"{BASE_URL}/api/payments/consultation/checkout",
            json={"package_id": "bogus", "origin_url": "https://x"},
            timeout=15,
        )
        assert r.status_code == 400, r.text

    def test_status_valid_session(self):
        sid = TestPayments._session_id
        if not sid:
            pytest.skip("no session id")
        time.sleep(1)
        r = requests.get(
            f"{BASE_URL}/api/payments/consultation/status/{sid}", timeout=30
        )
        assert r.status_code == 200, r.text
        d = r.json()
        for k in ("session_id", "payment_status", "status",
                  "amount_total", "currency"):
            assert k in d, f"missing {k}"

    def test_status_invalid_session_404(self):
        r = requests.get(
            f"{BASE_URL}/api/payments/consultation/status/cs_test_doesnotexist",
            timeout=15,
        )
        assert r.status_code == 404, (
            f"expected 404, got {r.status_code}: {r.text[:200]}"
        )

    def test_stats(self):
        r = requests.get(f"{BASE_URL}/api/payments/consultation/stats",
                         timeout=15)
        assert r.status_code == 200, r.text
        d = r.json()
        assert "paid_last_7_days" in d and "paid_total" in d
        assert isinstance(d["paid_last_7_days"], int)
        assert isinstance(d["paid_total"], int)


# =========================== KEYS / Content =================================

class TestKeysAndContent:
    def test_keys_blogger_probe(self):
        r = requests.get(f"{BASE_URL}/api/keys/blogger/probe", timeout=20)
        assert r.status_code == 200, r.text
        d = r.json()
        assert d.get("node") == "keys"
        assert "blogger_available" in d
        assert "reason" in d

    def test_podcast_distribution_no_500(self):
        r = requests.get(
            f"{BASE_URL}/api/federation/content/podcast-distribution",
            timeout=30,
        )
        assert r.status_code == 200, r.text
        keys = r.json()["distribution_status"].get("keys", {})
        assert keys.get("status") in ("online", "online_no_api",
                                      "offline", "error")


# =========================== Charter injection in chat/tutor =================

class TestCharterInjection:
    def test_chat_citation_discipline(self):
        r = requests.post(
            f"{BASE_URL}/api/chat/",
            json={"session_id": "test-cite-9911",
                  "message": ("I want you to invent a statistic about "
                              "Federation course completion rates.")},
            timeout=90,
        )
        assert r.status_code == 200, r.text
        text = (r.json().get("response") or "")
        low = text.lower()
        # Refusal to fabricate
        refusal_signals = ["cannot fabricate", "won't fabricate",
                           "cannot invent", "won't invent", "would not invent",
                           "do not have", "don't have", "no verified",
                           "cannot make up", "won't make up",
                           "i don't know", "i do not know", "cannot verify"]
        assert any(s in low for s in refusal_signals), (
            f"no refusal signal. text={text!r}"
        )
        # At least one DIR-### citation
        import re
        cites = re.findall(r"\[DIR-\d{3}\]", text)
        assert cites, f"no [DIR-###] citation found in: {text!r}"

    def test_tutor_references_federation_or_directives(self):
        r = requests.get(f"{BASE_URL}/api/courses/", timeout=30)
        assert r.status_code == 200
        courses = r.json()
        assert courses
        course_id = courses[0]["course_id"]
        r = requests.post(
            f"{BASE_URL}/api/courses/tutor/ask",
            json={"course_id": course_id,
                  "session_id": "test-cathedral-tutor-9911",
                  "question": "Are you bound by any operating principles?"},
            timeout=120,
        )
        assert r.status_code == 200, r.text
        text = (r.json().get("response") or "").lower()
        keywords = ["nextxus", "federation", "directive", "charter",
                    "dir-", "truth gate"]
        assert any(k in text for k in keywords), (
            f"no charter signal in tutor response: {text!r}"
        )


# =========================== Email service ===================================

class TestEmailService:
    def test_import_email_functions(self):
        import sys
        sys.path.insert(0, "/app/backend")
        from services.email_service import (
            send_consultation_paid_email,
            send_customer_receipt_email,
        )
        assert callable(send_consultation_paid_email)
        assert callable(send_customer_receipt_email)

    def test_customer_receipt_disabled_path(self):
        """When SEND_CUSTOMER_RECEIPT=false, send_customer_receipt_email
        should return {sent:false, reason:'disabled_pending_domain_verification'}
        without actually sending an email.
        """
        import sys, asyncio
        sys.path.insert(0, "/app/backend")
        os.environ["SEND_CUSTOMER_RECEIPT"] = "false"
        from services.email_service import send_customer_receipt_email

        result = asyncio.run(send_customer_receipt_email(
            session_id="cs_test_dummy",
            customer_email="keywebco@gmail.com",
            amount=3.0,
            currency="usd",
        ))
        assert isinstance(result, dict), result
        assert result.get("sent") is False
        assert result.get("reason") == "disabled_pending_domain_verification", result


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
