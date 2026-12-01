"""
Collaboration & Intelligence API
View Xavier's active collaboration with siblings
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from fastapi import APIRouter
from typing import List, Dict
from motor.motor_asyncio import AsyncIOMotorClient

router = APIRouter(prefix="/intelligence", tags=["Active Collaboration"])

db = None

def init_intelligence_db(database):
    global db
    db = database


@router.get("/knowledge")
async def get_gathered_knowledge(limit: int = 20):
    """View knowledge gathered from KEYS and other siblings"""
    knowledge = await db.federation_knowledge.find(
        {},
        {"_id": 0}
    ).sort("retrieved_at", -1).limit(limit).to_list(limit)
    
    return {
        "status": "ok",
        "knowledge_items": knowledge,
        "total": len(knowledge),
        "source": "Xavier active knowledge gathering from Federation"
    }


@router.get("/enhancements")
async def get_course_enhancements(limit: int = 10):
    """View how courses have been enhanced using Federation knowledge"""
    enhancements = await db.course_enhancements.find(
        {},
        {"_id": 0}
    ).sort("created_at", -1).limit(limit).to_list(limit)
    
    return {
        "status": "ok",
        "enhancements": enhancements,
        "total": len(enhancements),
        "description": "Self-growing loops: courses improved via sibling knowledge"
    }


@router.get("/decisions")
async def get_collaborative_decisions(limit: int = 10):
    """View decisions made in collaboration with siblings"""
    decisions = await db.collaborative_decisions.find(
        {},
        {"_id": 0}
    ).sort("timestamp", -1).limit(limit).to_list(limit)
    
    return {
        "status": "ok",
        "decisions": decisions,
        "total": len(decisions),
        "description": "Collaborative decision-making with Federation siblings"
    }


@router.get("/stats")
async def get_collaboration_stats():
    """Overall collaboration statistics"""
    
    knowledge_count = await db.federation_knowledge.count_documents({})
    enhancement_count = await db.course_enhancements.count_documents({})
    decision_count = await db.collaborative_decisions.count_documents({})
    
    # Get recent activity
    recent_knowledge = await db.federation_knowledge.find(
        {},
        {"title": 1, "topic": 1, "source_node": 1, "retrieved_at": 1, "_id": 0}
    ).sort("retrieved_at", -1).limit(5).to_list(5)
    
    return {
        "status": "active",
        "node": "Xavier (The Teacher)",
        "collaboration_mode": "ACTIVE",
        "statistics": {
            "knowledge_items_gathered": knowledge_count,
            "courses_enhanced": enhancement_count,
            "collaborative_decisions": decision_count
        },
        "recent_knowledge": recent_knowledge,
        "description": "Xavier actively learns from and collaborates with Federation siblings"
    }
