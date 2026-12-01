"""
Chat API Routes - Xavier (The Teacher)
Intelligent conversational AI powered by Gemini 2.5 Flash
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
import uuid
import logging

from services.intelligent_chat import get_chat_service, init_chat_db

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/chat", tags=["chat"])

# Database reference
db = None


def init_chat_routes_db(database):
    """Initialize database for chat routes"""
    global db
    db = database
    init_chat_db(database)


# ==================== MODELS ====================

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None  # If not provided, creates new session


class ChatResponse(BaseModel):
    response: str
    session_id: str


class ChatHistoryResponse(BaseModel):
    session_id: str
    messages: list
    total_count: int


# ==================== ROUTES ====================

@router.post("/", response_model=ChatResponse)
async def send_message(request: ChatRequest):
    """
    Send a message to Xavier and get an intelligent response
    
    This uses Gemini 2.5 Flash for cost-effective conversational AI.
    Xavier will answer questions about courses, the Federation, and education.
    """
    try:
        # Generate session ID if not provided
        session_id = request.session_id or f"session_{uuid.uuid4().hex[:16]}"
        
        # Get chat service
        chat_service = get_chat_service()
        
        # Get response
        response = await chat_service.chat(
            session_id=session_id,
            user_message=request.message
        )
        
        return ChatResponse(
            response=response,
            session_id=session_id
        )
        
    except Exception as e:
        logger.error(f"Chat endpoint error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/history/{session_id}", response_model=ChatHistoryResponse)
async def get_history(session_id: str, limit: int = 20):
    """
    Get conversation history for a session
    """
    try:
        chat_service = get_chat_service()
        
        messages = await chat_service.get_conversation_history(
            session_id=session_id,
            limit=limit
        )
        
        return ChatHistoryResponse(
            session_id=session_id,
            messages=messages,
            total_count=len(messages)
        )
        
    except Exception as e:
        logger.error(f"History endpoint error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/stats")
async def get_chat_stats():
    """
    Get chat system statistics
    """
    try:
        chat_service = get_chat_service()
        stats = await chat_service.get_stats()
        return stats
        
    except Exception as e:
        logger.error(f"Stats endpoint error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/session/{session_id}")
async def clear_session(session_id: str):
    """
    Clear a chat session (deletes history)
    """
    try:
        if db is None:
            raise HTTPException(status_code=500, detail="Database not initialized")
        
        # Delete messages
        result = await db.chat_messages.delete_many({"session_id": session_id})
        
        # Delete session
        await db.chat_sessions.delete_one({"session_id": session_id})
        
        return {
            "status": "success",
            "session_id": session_id,
            "messages_deleted": result.deleted_count
        }
        
    except Exception as e:
        logger.error(f"Clear session error: {e}")
        raise HTTPException(status_code=500, detail=str(e))
