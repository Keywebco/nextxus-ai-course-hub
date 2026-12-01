"""
Xavier — Unified Knowledge Professor: Backend regression tests for
the new Ethical AI Development Track + recompiled Library document.

Covers:
  * GET /api/courses/ returns 200 and includes the 5 ethical-ai-track courses
    with track_id, track_position, price=0, and Module objects carrying both
    `duration` and `topics` fields (the Pydantic regression fix).
  * GET /api/library/documents/ethical_ai_track_complete returns 200 and
    content_length > 9000 chars.
"""

import os
import pytest
import requests

BASE_URL = os.environ.get("REACT_APP_BACKEND_URL", "https://ai-course-hub-585.preview.emergentagent.com").rstrip("/")


@pytest.fixture(scope="module")
def api():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json"})
    return s


# ---------------------- Courses API: Ethical AI Track ----------------------

class TestEthicalAITrackCourses:
    def test_courses_endpoint_returns_200(self, api):
        r = api.get(f"{BASE_URL}/api/courses/", timeout=30)
        assert r.status_code == 200, f"Expected 200 got {r.status_code}: {r.text[:300]}"
        data = r.json()
        assert isinstance(data, list)
        assert len(data) > 0

    def test_track_has_exactly_five_courses(self, api):
        r = api.get(f"{BASE_URL}/api/courses/", timeout=30)
        data = r.json()
        track = [c for c in data if c.get("track_id") == "ethical-ai-track"]
        assert len(track) == 5, f"Expected 5 ethical-ai-track courses, got {len(track)}"

    def test_track_courses_have_required_ids_and_positions(self, api):
        r = api.get(f"{BASE_URL}/api/courses/", timeout=30)
        track = sorted(
            [c for c in r.json() if c.get("track_id") == "ethical-ai-track"],
            key=lambda c: c.get("track_position", 999),
        )
        expected_ids = [f"ethical_{i:03d}" for i in range(1, 6)]
        actual_ids = [c.get("course_id") for c in track]
        assert actual_ids == expected_ids, f"course_id order wrong: {actual_ids}"
        positions = [c.get("track_position") for c in track]
        assert positions == [1, 2, 3, 4, 5], f"track_position order wrong: {positions}"

    def test_track_courses_are_free(self, api):
        r = api.get(f"{BASE_URL}/api/courses/", timeout=30)
        track = [c for c in r.json() if c.get("track_id") == "ethical-ai-track"]
        for c in track:
            assert c.get("price") == 0 or c.get("price") == 0.0, (
                f"{c.get('course_id')} price expected 0, got {c.get('price')}"
            )

    def test_track_modules_have_duration_and_topics(self, api):
        """Regression: Pydantic Module response_model previously stripped
        these out — must now flow through for all modules of every track course."""
        r = api.get(f"{BASE_URL}/api/courses/", timeout=30)
        track = [c for c in r.json() if c.get("track_id") == "ethical-ai-track"]
        for c in track:
            modules = c.get("modules", [])
            assert len(modules) > 0, f"{c.get('course_id')} has no modules"
            for m in modules:
                assert "duration" in m, f"{c.get('course_id')} module missing duration: {m}"
                assert "topics" in m, f"{c.get('course_id')} module missing topics: {m}"
                assert isinstance(m["topics"], list)


# ---------------------- Library: recompiled Track document ----------------------

class TestLibraryTrackDocument:
    DOC_ID = "ethical_ai_track_complete"

    def test_library_document_returns_200(self, api):
        r = api.get(f"{BASE_URL}/api/library/documents/{self.DOC_ID}", timeout=30)
        assert r.status_code == 200, f"Expected 200 got {r.status_code}: {r.text[:300]}"

    def test_library_document_content_length_over_9000(self, api):
        r = api.get(f"{BASE_URL}/api/library/documents/{self.DOC_ID}", timeout=30)
        data = r.json()
        # support either flat or nested shape
        content = data.get("content") or (data.get("document") or {}).get("content") or ""
        assert isinstance(content, str)
        assert len(content) > 9000, f"content too short: {len(content)} chars"

    def test_library_document_has_expected_title(self, api):
        r = api.get(f"{BASE_URL}/api/library/documents/{self.DOC_ID}", timeout=30)
        data = r.json()
        title = data.get("title") or (data.get("document") or {}).get("title") or ""
        assert "Ethical AI" in title, f"Unexpected title: {title!r}"
