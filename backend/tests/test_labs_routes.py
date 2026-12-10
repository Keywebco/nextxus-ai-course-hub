"""Tests for /api/labs/* — verifies graceful fallback when DEEPAI_API_KEY is blank."""
import os
import io
import requests

BASE_URL = os.environ.get("REACT_APP_BACKEND_URL", "https://ai-course-hub-585.preview.emergentagent.com").rstrip("/")
FRIENDLY = "Service temporarily unavailable. Please try again shortly."


def test_labs_status_not_configured():
    r = requests.get(f"{BASE_URL}/api/labs/status", timeout=30)
    assert r.status_code == 200
    data = r.json()
    assert "configured" in data
    assert data["configured"] is False


def test_labs_math_returns_503():
    r = requests.post(f"{BASE_URL}/api/labs/math", json={"text": "2+2"}, timeout=30)
    assert r.status_code == 503
    assert r.json().get("detail") == FRIENDLY


def test_labs_text2img_returns_503():
    r = requests.post(f"{BASE_URL}/api/labs/text2img", json={"prompt": "test"}, timeout=30)
    assert r.status_code == 503
    assert r.json().get("detail") == FRIENDLY


def test_labs_colorizer_missing_file_422():
    r = requests.post(f"{BASE_URL}/api/labs/colorizer", timeout=30)
    assert r.status_code == 422


def test_labs_colorizer_with_file_returns_503():
    files = {"image": ("test.png", io.BytesIO(b"\x89PNG\r\n\x1a\nfake"), "image/png")}
    r = requests.post(f"{BASE_URL}/api/labs/colorizer", files=files, timeout=30)
    assert r.status_code == 503
    assert r.json().get("detail") == FRIENDLY


def test_labs_humanizer_returns_503():
    r = requests.post(f"{BASE_URL}/api/labs/humanizer", json={"text": "ai text"}, timeout=30)
    assert r.status_code == 503
    assert r.json().get("detail") == FRIENDLY


def test_labs_generate_alias_returns_503():
    r = requests.post(f"{BASE_URL}/api/labs/generate", json={"prompt": "test"}, timeout=30)
    assert r.status_code == 503
    assert r.json().get("detail") == FRIENDLY
