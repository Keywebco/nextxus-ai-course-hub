"""
Course Management Routes
Xavier - The Teacher
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime, timezone
from motor.motor_asyncio import AsyncIOMotorClient
import os

# Import collaboration features
from collaboration import (
    notify_siblings_new_course,
    enhance_course_with_federation_knowledge,
    init_collaboration_db
)

router = APIRouter(prefix="/courses", tags=["Courses"])

# Database will be injected
db = None

def init_courses_db(database):
    """Initialize database connection"""
    global db
    db = database
    # Also initialize collaboration database
    init_collaboration_db(database)


# ==================== MODELS ====================

class Module(BaseModel):
    """Course module/section"""
    module_id: str
    title: str
    description: str
    duration: str  # e.g., "2 weeks"
    topics: List[str]


class Course(BaseModel):
    """Complete course definition"""
    course_id: str = Field(default_factory=lambda: f"course_{int(datetime.now(timezone.utc).timestamp())}")
    title: str
    subject: str  # Art, Science, History, AI/ML, etc.
    level: str  # Beginner, Intermediate, Advanced
    description: str
    instructor: str
    duration: str  # e.g., "8 weeks"
    price: float
    modules: List[Module]
    prerequisites: List[str] = []
    learning_outcomes: List[str] = []
    thumbnail_url: Optional[str] = None
    gumroad_url: Optional[str] = None  # When set, "Enroll Now" goes to Gumroad
    created_at: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    updated_at: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    status: str = "active"  # active, draft, archived
    # Track membership — surfaced by TracksFeatureStrip on the catalog
    track_id: Optional[str] = None
    track_position: Optional[int] = None


class Enrollment(BaseModel):
    """Student course enrollment"""
    enrollment_id: str = Field(default_factory=lambda: f"enroll_{int(datetime.now(timezone.utc).timestamp())}")
    student_email: str
    course_id: str
    enrolled_at: str = Field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    progress: float = 0.0  # 0.0 to 100.0
    completed: bool = False
    completion_date: Optional[str] = None


# ==================== ROUTES ====================

@router.get("/", response_model=List[Course])
async def get_all_courses(subject: Optional[str] = None, level: Optional[str] = None):
    """Get all courses, optionally filtered by subject and level"""
    query = {"status": "active"}
    if subject:
        query["subject"] = subject
    if level:
        query["level"] = level
    
    courses = await db.courses.find(query, {"_id": 0}).to_list(1000)
    return courses


@router.get("/subjects")
async def get_subjects():
    """Get list of all available subjects"""
    subjects = await db.courses.distinct("subject", {"status": "active"})
    return {"subjects": subjects}


@router.get("/{course_id}", response_model=Course)
async def get_course(course_id: str):
    """Get a specific course by ID"""
    course = await db.courses.find_one({"course_id": course_id}, {"_id": 0})
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course


@router.post("/", response_model=Course)
async def create_course(course: Course):
    """Create a new course and notify Federation siblings"""
    course_dict = course.model_dump()
    await db.courses.insert_one(course_dict)
    
    # 🌐 ACTIVE COLLABORATION: Notify all siblings of new course
    try:
        await notify_siblings_new_course(course_dict)
    except Exception as e:
        # Don't fail course creation if notification fails
        print(f"Warning: Failed to notify siblings: {e}")
    
    # 🧠 SELF-GROWING: Enhance course with Federation knowledge
    try:
        await enhance_course_with_federation_knowledge(
            course.course_id,
            course.subject
        )
    except Exception as e:
        print(f"Warning: Failed to enhance course: {e}")
    
    return course


@router.put("/{course_id}", response_model=Course)
async def update_course(course_id: str, course: Course):
    """Update an existing course"""
    course_dict = course.model_dump()
    course_dict["updated_at"] = datetime.now(timezone.utc).isoformat()
    
    result = await db.courses.update_one(
        {"course_id": course_id},
        {"$set": course_dict}
    )
    
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Course not found")
    
    return course


@router.post("/enroll")
async def enroll_in_course(enrollment: Enrollment):
    """Enroll a student in a course"""
    # Check if course exists
    course = await db.courses.find_one({"course_id": enrollment.course_id}, {"_id": 0})
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    
    # Check if already enrolled
    existing = await db.enrollments.find_one({
        "student_email": enrollment.student_email,
        "course_id": enrollment.course_id
    }, {"_id": 0})
    
    if existing:
        raise HTTPException(status_code=400, detail="Already enrolled in this course")
    
    # Create enrollment
    enrollment_dict = enrollment.model_dump()
    await db.enrollments.insert_one(enrollment_dict)
    
    return {
        "status": "success",
        "message": f"Enrolled in {course['title']}",
        "enrollment": enrollment
    }


@router.get("/enrollments/{student_email}")
async def get_student_enrollments(student_email: str):
    """Get all enrollments for a student"""
    enrollments = await db.enrollments.find(
        {"student_email": student_email},
        {"_id": 0}
    ).to_list(1000)
    
    # Enrich with course details (single batched query)
    course_ids = list({e["course_id"] for e in enrollments})
    if course_ids:
        courses = await db.courses.find(
            {"course_id": {"$in": course_ids}},
            {"_id": 0, "course_id": 1, "title": 1, "subject": 1, "instructor": 1}
        ).to_list(len(course_ids))
        course_map = {c["course_id"]: c for c in courses}
        for enrollment in enrollments:
            course = course_map.get(enrollment["course_id"])
            if course:
                enrollment["course_details"] = {
                    k: v for k, v in course.items() if k != "course_id"
                }
    
    return {"enrollments": enrollments}
