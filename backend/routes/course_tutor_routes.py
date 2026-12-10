"""
Course Tutor API Routes
Interactive AI teaching assistants for each course
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import uuid
import logging

from services.course_tutors import create_course_tutor, init_course_tutor_db

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/courses/tutor", tags=["course-tutors"])

# Database reference
db = None


def init_tutor_routes_db(database):
    """Initialize database for tutor routes"""
    global db
    db = database
    init_course_tutor_db(database)


# ==================== MODELS ====================

class TutorQuestion(BaseModel):
    course_id: str
    question: str
    session_id: Optional[str] = None


class TutorResponse(BaseModel):
    response: str
    session_id: str
    course_id: str
    course_title: str


# ==================== ROUTES ====================

@router.post("/ask", response_model=TutorResponse)
async def ask_course_tutor(request: TutorQuestion):
    """
    Ask a question to a course-specific AI tutor
    
    Each course has a dedicated teaching assistant that knows the course material deeply.
    The tutor will answer questions, explain concepts, and guide learning.
    """
    try:
        # Generate session ID if not provided
        session_id = request.session_id or f"tutor_session_{uuid.uuid4().hex[:16]}"
        
        # Create course tutor
        tutor = await create_course_tutor(request.course_id)
        
        # Get response
        response = await tutor.ask_tutor(
            question=request.question,
            session_id=session_id
        )
        
        return TutorResponse(
            response=response,
            session_id=session_id,
            course_id=request.course_id,
            course_title=tutor.course_data.get("title", "Unknown Course")
        )
        
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Tutor endpoint error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/stats/{course_id}")
async def get_tutor_stats(course_id: str):
    """
    Get statistics for a course tutor
    (How many questions asked, etc.)
    """
    try:
        if db is None:
            raise HTTPException(status_code=500, detail="Database not initialized")
        
        total_questions = await db.tutor_interactions.count_documents(
            {"course_id": course_id}
        )
        
        unique_sessions = await db.tutor_interactions.distinct(
            "session_id",
            {"course_id": course_id}
        )
        
        return {
            "course_id": course_id,
            "total_questions": total_questions,
            "unique_sessions": len(unique_sessions),
            "status": "active"
        }
        
    except Exception as e:
        logger.error(f"Tutor stats error: {e}")
        raise HTTPException(status_code=500, detail=str(e))
