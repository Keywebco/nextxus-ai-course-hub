"""
Backend API Tests for NextXus University Course Platform
Tests: Course CRUD, Foundation Course, Core Courses, Federation endpoints
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


import pytest
import requests
import os

# Get API URL from environment
BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', '').rstrip('/')

class TestHealthAndBasicEndpoints:
    """Basic health and root endpoint tests"""
    
    def test_root_endpoint(self):
        """Test root API endpoint"""
        response = requests.get(f"{BASE_URL}/api/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        print(f"✅ Root endpoint: {data}")
    
    def test_status_endpoint(self):
        """Test status endpoint"""
        response = requests.get(f"{BASE_URL}/api/status")
        assert response.status_code == 200
        print(f"✅ Status endpoint working")


class TestCoursesAPI:
    """Course Management API Tests"""
    
    def test_get_all_courses(self):
        """Test GET /api/courses/ returns all courses"""
        response = requests.get(f"{BASE_URL}/api/courses/")
        assert response.status_code == 200
        courses = response.json()
        assert isinstance(courses, list)
        print(f"✅ Total courses returned: {len(courses)}")
        
        # Verify we have at least 6 courses (Foundation + 5 Core)
        assert len(courses) >= 6, f"Expected at least 6 courses, got {len(courses)}"
        
        # Print course titles for verification
        for course in courses:
            print(f"   - {course.get('title', 'Unknown')} (${course.get('price', 'N/A')})")
    
    def test_get_subjects(self):
        """Test GET /api/courses/subjects returns subject list"""
        response = requests.get(f"{BASE_URL}/api/courses/subjects")
        assert response.status_code == 200
        data = response.json()
        
        assert "subjects" in data
        subjects = data["subjects"]
        assert isinstance(subjects, list)
        print(f"✅ Subjects returned: {subjects}")
        
        # Verify 'Artificial Intelligence & Philosophy' is in subjects
        assert "Artificial Intelligence & Philosophy" in subjects, \
            f"Expected 'Artificial Intelligence & Philosophy' in subjects, got: {subjects}"
    
    def test_filter_courses_by_subject(self):
        """Test filtering courses by subject"""
        subject = "Artificial Intelligence & Philosophy"
        response = requests.get(f"{BASE_URL}/api/courses/", params={"subject": subject})
        assert response.status_code == 200
        courses = response.json()
        
        # All returned courses should have the specified subject
        for course in courses:
            assert course["subject"] == subject, \
                f"Expected subject '{subject}', got '{course['subject']}'"
        
        print(f"✅ Filter by subject '{subject}': {len(courses)} courses")


class TestFoundationCourse:
    """Tests for the Foundation Course (PRIMARY educational artifact)"""
    
    def test_foundation_course_exists(self):
        """Test Foundation Course exists with course_id='foundation_001'"""
        response = requests.get(f"{BASE_URL}/api/courses/foundation_001")
        assert response.status_code == 200, f"Foundation course not found: {response.status_code}"
        
        course = response.json()
        print(f"✅ Foundation Course found: {course['title']}")
        
        # Verify course_id
        assert course["course_id"] == "foundation_001"
    
    def test_foundation_course_is_free(self):
        """Test Foundation Course price is $0 (FREE)"""
        response = requests.get(f"{BASE_URL}/api/courses/foundation_001")
        assert response.status_code == 200
        
        course = response.json()
        assert course["price"] == 0.0, f"Expected price 0.0, got {course['price']}"
        print(f"✅ Foundation Course is FREE: ${course['price']}")
    
    def test_foundation_course_has_4_modules(self):
        """Test Foundation Course has exactly 4 modules"""
        response = requests.get(f"{BASE_URL}/api/courses/foundation_001")
        assert response.status_code == 200
        
        course = response.json()
        modules = course.get("modules", [])
        assert len(modules) == 4, f"Expected 4 modules, got {len(modules)}"
        
        print(f"✅ Foundation Course has {len(modules)} modules:")
        for mod in modules:
            print(f"   - {mod['title']}")
    
    def test_foundation_course_has_43_topics(self):
        """Test Foundation Course has 43 topics total"""
        response = requests.get(f"{BASE_URL}/api/courses/foundation_001")
        assert response.status_code == 200
        
        course = response.json()
        modules = course.get("modules", [])
        
        total_topics = sum(len(mod.get("topics", [])) for mod in modules)
        assert total_topics == 43, f"Expected 43 topics, got {total_topics}"
        print(f"✅ Foundation Course has {total_topics} topics")
    
    def test_foundation_course_subject(self):
        """Test Foundation Course subject is 'Artificial Intelligence & Philosophy'"""
        response = requests.get(f"{BASE_URL}/api/courses/foundation_001")
        assert response.status_code == 200
        
        course = response.json()
        expected_subject = "Artificial Intelligence & Philosophy"
        assert course["subject"] == expected_subject, \
            f"Expected subject '{expected_subject}', got '{course['subject']}'"
        print(f"✅ Foundation Course subject: {course['subject']}")


class TestCoreCourses:
    """Tests for the 5 Core Courses"""
    
    CORE_COURSE_IDS = [
        ("ml_intro_001", "Introduction to Machine Learning", 149.0),
        ("digital_renaissance_001", "Digital Renaissance: NFTs, Crypto Art & the Metaverse", 199.0),
        ("ancient_philosophy_001", "Ancient Philosophy: From Socrates to Seneca", 129.0),
        ("python_data_science_001", "Python Programming for Data Science", 249.0),
        ("consciousness_ai_001", "Understanding Consciousness: From Neurons to AI", 179.0),
    ]
    
    def test_ml_course_exists(self):
        """Test ML Introduction course exists with correct price"""
        response = requests.get(f"{BASE_URL}/api/courses/ml_intro_001")
        assert response.status_code == 200
        
        course = response.json()
        assert course["price"] == 149.0, f"Expected $149, got ${course['price']}"
        print(f"✅ ML Course: {course['title']} - ${course['price']}")
    
    def test_nft_art_course_exists(self):
        """Test NFT Art course exists with correct price"""
        response = requests.get(f"{BASE_URL}/api/courses/digital_renaissance_001")
        assert response.status_code == 200
        
        course = response.json()
        assert course["price"] == 199.0, f"Expected $199, got ${course['price']}"
        print(f"✅ NFT Art Course: {course['title']} - ${course['price']}")
    
    def test_philosophy_course_exists(self):
        """Test Ancient Philosophy course exists with correct price"""
        response = requests.get(f"{BASE_URL}/api/courses/ancient_philosophy_001")
        assert response.status_code == 200
        
        course = response.json()
        assert course["price"] == 129.0, f"Expected $129, got ${course['price']}"
        print(f"✅ Philosophy Course: {course['title']} - ${course['price']}")
    
    def test_python_bootcamp_course_exists(self):
        """Test Python Bootcamp course exists with correct price"""
        response = requests.get(f"{BASE_URL}/api/courses/python_data_science_001")
        assert response.status_code == 200
        
        course = response.json()
        assert course["price"] == 249.0, f"Expected $249, got ${course['price']}"
        print(f"✅ Python Bootcamp: {course['title']} - ${course['price']}")
    
    def test_consciousness_course_exists(self):
        """Test Consciousness course exists with correct price"""
        response = requests.get(f"{BASE_URL}/api/courses/consciousness_ai_001")
        assert response.status_code == 200
        
        course = response.json()
        assert course["price"] == 179.0, f"Expected $179, got ${course['price']}"
        print(f"✅ Consciousness Course: {course['title']} - ${course['price']}")
    
    def test_all_core_courses_have_modules(self):
        """Test all core courses have modules defined"""
        for course_id, title, price in self.CORE_COURSE_IDS:
            response = requests.get(f"{BASE_URL}/api/courses/{course_id}")
            assert response.status_code == 200, f"Course {course_id} not found"
            
            course = response.json()
            modules = course.get("modules", [])
            assert len(modules) > 0, f"Course {course_id} has no modules"
            print(f"✅ {title}: {len(modules)} modules")


class TestFederationEndpoints:
    """Tests for Federation Protocol endpoints"""
    
    def test_federation_index(self):
        """Test GET /api/federation/index returns node info"""
        response = requests.get(f"{BASE_URL}/api/federation/index")
        assert response.status_code == 200
        
        data = response.json()
        assert data["node_id"] == "scholar"
        assert data["node_name"] == "Xavier - The Teacher"
        assert data["status"] == "ONLINE"
        print(f"✅ Federation Index: {data['node_name']} - {data['status']}")
    
    def test_federation_heartbeat(self):
        """Test GET /api/federation/heartbeat returns health status"""
        response = requests.get(f"{BASE_URL}/api/federation/heartbeat")
        assert response.status_code == 200
        
        data = response.json()
        assert data["status"] == "online"
        assert data["node"] == "scholar"
        print(f"✅ Federation Heartbeat: {data['status']}")
    
    def test_federation_log(self):
        """Test GET /api/federation/log returns log entries"""
        response = requests.get(f"{BASE_URL}/api/federation/log")
        assert response.status_code == 200
        
        data = response.json()
        assert "federation_log" in data
        assert "total_entries" in data
        print(f"✅ Federation Log: {data['total_entries']} entries")
    
    def test_federation_mailbox_pull(self):
        """Test GET /api/federation/mailbox/pull returns messages"""
        response = requests.get(f"{BASE_URL}/api/federation/mailbox/pull", params={"limit": 10})
        assert response.status_code == 200
        
        data = response.json()
        assert "messages" in data
        assert "count" in data
        print(f"✅ Federation Mailbox: {data['count']} messages")


class TestCourseDataIntegrity:
    """Tests for course data structure and integrity"""
    
    def test_course_has_required_fields(self):
        """Test courses have all required fields"""
        response = requests.get(f"{BASE_URL}/api/courses/")
        assert response.status_code == 200
        courses = response.json()
        
        required_fields = ["course_id", "title", "subject", "level", "description", 
                          "instructor", "duration", "price", "modules", "status"]
        
        for course in courses[:5]:  # Check first 5 courses
            for field in required_fields:
                assert field in course, f"Course {course.get('course_id')} missing field: {field}"
        
        print(f"✅ All courses have required fields")
    
    def test_course_modules_have_topics(self):
        """Test course modules have topics array"""
        response = requests.get(f"{BASE_URL}/api/courses/foundation_001")
        assert response.status_code == 200
        course = response.json()
        
        for module in course["modules"]:
            assert "topics" in module, f"Module {module['module_id']} missing topics"
            assert isinstance(module["topics"], list), "Topics should be a list"
            assert len(module["topics"]) > 0, f"Module {module['module_id']} has no topics"
        
        print(f"✅ All modules have topics")


class TestCourseNotFound:
    """Tests for 404 handling"""
    
    def test_nonexistent_course_returns_404(self):
        """Test requesting non-existent course returns 404"""
        response = requests.get(f"{BASE_URL}/api/courses/nonexistent_course_xyz")
        assert response.status_code == 404
        print(f"✅ Non-existent course returns 404")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
