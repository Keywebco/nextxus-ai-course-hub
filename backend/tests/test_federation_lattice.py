"""SFUI-008 Lattice + Persona Faces regression tests.

Covers:
  - GET /api/federation/nodes  (registry of 5 pillars)
  - GET /api/federation/status (self + sibling summary)
  - GET /api/federation/all    (live health probe; self short-circuit)
  - Regression: /api/federation/whole, /api/federation/identity, /api/federation/heartbeat
"""
import os
import pytest
import requests

BASE_URL = os.environ.get("REACT_APP_BACKEND_URL").rstrip("/")
EXPECTED_NODE_IDS = {"roger", "aria", "xavier", "storefront", "axiom"}


@pytest.fixture(scope="module")
def s():
    sess = requests.Session()
    sess.headers.update({"Content-Type": "application/json"})
    return sess


# ---------- SFUI-008 /nodes ----------
class TestLatticeNodes:
    def test_nodes_status(self, s):
        r = s.get(f"{BASE_URL}/api/federation/nodes", timeout=15)
        assert r.status_code == 200, r.text

    def test_nodes_shape_and_keys(self, s):
        r = s.get(f"{BASE_URL}/api/federation/nodes", timeout=15)
        body = r.json()
        assert "nodes" in body and "self" in body
        nodes = body["nodes"]
        assert set(nodes.keys()) == EXPECTED_NODE_IDS, f"got {set(nodes.keys())}"
        # required fields per node
        for nid, node in nodes.items():
            for f in ("name", "role", "url", "type"):
                assert f in node, f"{nid} missing {f}"
            assert node["url"].startswith("https://"), nid
            assert ".emergent.host" not in node["url"], nid

    def test_self_identity(self, s):
        body = s.get(f"{BASE_URL}/api/federation/nodes", timeout=15).json()
        slf = body["self"]
        assert slf["node_id"] == "xavier"
        assert slf["name"] == "Xavier"
        assert "Teacher" in slf["role"]
        assert slf["url"] == "https://nextxus.help"
        assert slf["status"] == "ONLINE"


# ---------- SFUI-008 /status ----------
class TestLatticeStatus:
    def test_status_200(self, s):
        r = s.get(f"{BASE_URL}/api/federation/status", timeout=15)
        assert r.status_code == 200, r.text

    def test_status_self_block(self, s):
        body = s.get(f"{BASE_URL}/api/federation/status", timeout=15).json()
        slf = body["self"]
        for k in ("node_id", "name", "role", "url", "status",
                  "doctrine_version", "wire_protocol_version",
                  "echo_protocol_version", "timestamp"):
            assert k in slf, f"self missing {k}"
        assert slf["node_id"] == "xavier"

    def test_status_siblings_excludes_self(self, s):
        body = s.get(f"{BASE_URL}/api/federation/status", timeout=15).json()
        siblings = body["siblings"]
        assert "xavier" not in siblings
        assert set(siblings.keys()) == EXPECTED_NODE_IDS - {"xavier"}
        for nid, sib in siblings.items():
            assert "last_known_status" in sib
            assert "url" in sib
        assert body["nodes_total"] == 5


# ---------- SFUI-008 /all ----------
class TestLatticeAll:
    def test_all_200_and_shape(self, s):
        r = s.get(f"{BASE_URL}/api/federation/all", timeout=30)
        assert r.status_code == 200, r.text
        body = r.json()
        for k in ("lattice_status", "nodes_online", "nodes_total",
                  "nodes", "self", "timestamp"):
            assert k in body, k
        assert body["nodes_total"] == 5
        assert body["lattice_status"] in ("operational", "degraded", "offline")
        assert isinstance(body["nodes_online"], int)
        assert set(body["nodes"].keys()) == EXPECTED_NODE_IDS

    def test_all_self_short_circuit(self, s):
        body = s.get(f"{BASE_URL}/api/federation/all", timeout=30).json()
        xv = body["nodes"]["xavier"]
        assert xv["status"] == "ONLINE", xv
        assert xv.get("self") is True
        assert xv.get("latency_ms") == 0
        assert xv["url"] == "https://nextxus.help"

    def test_all_node_url_fields(self, s):
        body = s.get(f"{BASE_URL}/api/federation/all", timeout=30).json()
        for nid, n in body["nodes"].items():
            assert "url" in n and n["url"].startswith("https://"), nid
            assert ".emergent.host" not in n["url"], nid

    def test_all_nodes_online_when_operational(self, s):
        """Soft check: report actual online count for visibility."""
        body = s.get(f"{BASE_URL}/api/federation/all", timeout=30).json()
        print(f"\nLATTICE: status={body['lattice_status']} "
              f"online={body['nodes_online']}/{body['nodes_total']}")
        for nid, n in body["nodes"].items():
            print(f"  {nid}: {n.get('status')} url={n.get('url')} "
                  f"latency_ms={n.get('latency_ms')} err={n.get('error','')}")


# ---------- Regression ----------
class TestRegression:
    def test_whole_200(self, s):
        r = s.get(f"{BASE_URL}/api/federation/whole", timeout=15)
        assert r.status_code == 200, r.text

    def test_identity_200(self, s):
        r = s.get(f"{BASE_URL}/api/federation/identity", timeout=15)
        assert r.status_code == 200, r.text

    def test_heartbeat_200(self, s):
        r = s.get(f"{BASE_URL}/api/federation/heartbeat", timeout=15)
        assert r.status_code == 200, r.text
