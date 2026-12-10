"""
Agent Zero API Endpoints
Universal Coordination System for Xavier
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from fastapi import APIRouter, HTTPException
from typing import List, Optional
from pydantic import BaseModel
from agent_zero import (
    EntityCapability,
    TaskDelegation,
    QualityGatekeeper,
    FederationCoordinator,
    init_agent_zero_db
)
import uuid
from datetime import datetime, timezone

router = APIRouter(prefix="/agent-zero", tags=["Agent Zero - Universal Coordination"])

db = None

def init_agent_zero_routes_db(database):
    global db
    db = database
    init_agent_zero_db(database)


# ==================== MODELS ====================

class DelegationRequest(BaseModel):
    task: str
    user_context: str = ""
    priority: str = "medium"


class PerformanceUpdate(BaseModel):
    entity_id: str
    delegation_id: str
    success: bool
    confidence: float = 0.9
    feedback: str = ""


class CourseQualityCheck(BaseModel):
    course_id: str


# ==================== ENDPOINTS ====================

@router.post("/register")
async def register_entity(capability: EntityCapability):
    """
    Register an entity (AI, bot, human, service) with Agent Zero
    
    This allows the entity to receive delegated tasks
    """
    await FederationCoordinator.register_entity(capability)
    return {
        "status": "registered",
        "entity_id": capability.entity_id,
        "message": f"Entity '{capability.name}' registered successfully"
    }


@router.post("/delegate")
async def delegate_task(request: DelegationRequest):
    """
    Delegate a task to the best available entity
    
    Agent Zero will route this to the most capable sibling
    """
    delegation_id = f"del_{uuid.uuid4().hex[:12]}"
    
    # Find best entity for the task
    best_entity = await FederationCoordinator.find_best_entity(request.task)
    
    if not best_entity:
        raise HTTPException(
            status_code=503,
            detail="No entities available to handle this task"
        )
    
    # Log the delegation
    if db is not None:
        await db.agent_zero_delegations.insert_one({
            "delegation_id": delegation_id,
            "task": request.task,
            "user_context": request.user_context,
            "priority": request.priority,
            "routed_to": best_entity["entity_id"],
            "routed_to_name": best_entity["name"],
            "delegated_at": datetime.now(timezone.utc).isoformat(),
            "status": "delegated"
        })
    
    return {
        "delegation_id": delegation_id,
        "entity": best_entity["entity_id"],
        "entity_name": best_entity["name"],
        "confidence": best_entity.get("trust_score", 0.85),
        "reasoning": f"Selected {best_entity['name']} based on domain expertise and trust score",
        "status": "delegated"
    }


@router.post("/performance")
async def update_performance(update: PerformanceUpdate):
    """
    Report the outcome of a delegated task
    
    This helps Agent Zero learn and improve routing decisions
    """
    await FederationCoordinator.record_delegation_outcome(
        entity_id=update.entity_id,
        delegation_id=update.delegation_id,
        success=update.success,
        confidence=update.confidence
    )
    
    return {
        "status": "recorded",
        "entity_id": update.entity_id,
        "delegation_id": update.delegation_id,
        "message": "Performance metrics updated"
    }


@router.get("/capabilities")
async def query_capabilities(entity_id: Optional[str] = None):
    """
    Query capabilities of entities registered with Agent Zero
    """
    if db is None:
        return {"entities": []}
    
    query = {"entity_id": entity_id} if entity_id else {}
    entities = await db.agent_zero_capabilities.find(query, {"_id": 0}).to_list(1000)
    
    if entity_id and not entities:
        raise HTTPException(status_code=404, detail=f"Entity '{entity_id}' not found")
    
    return {
        "entities": entities,
        "total": len(entities)
    }


@router.post("/quality-check")
async def check_course_quality(request: CourseQualityCheck):
    """
    Agent Zero quality gate: Check if a course meets quality standards
    
    Returns rating and whether it should be published
    """
    if db is None:
        raise HTTPException(status_code=503, detail="Database not available")
    
    # Get the course
    course = await db.courses.find_one({"course_id": request.course_id}, {"_id": 0})
    
    if not course:
        raise HTTPException(status_code=404, detail=f"Course '{request.course_id}' not found")
    
    # Run Agent Zero quality check
    should_publish, rating = await QualityGatekeeper.witness_gate_course(course)
    
    return {
        "course_id": request.course_id,
        "agent": "agent_zero",
        "rating": rating.rating,
        "threshold": rating.threshold,
        "pass": rating.pass_quality,
        "confidence_class": rating.confidence_class,
        "should_publish": should_publish,
        "reasons": rating.reasons,
        "dominant_vectors": rating.dominant_vectors,
        "missing_vectors": rating.missing_vectors,
        "recommendation": (
            "Course meets quality standards and can be published"
            if should_publish
            else "Course needs improvement before publication"
        )
    }


@router.get("/delegations")
async def get_delegations(limit: int = 50):
    """
    View recent task delegations made by Agent Zero
    """
    if db is None:
        return {"delegations": []}
    
    delegations = await db.agent_zero_delegations.find(
        {},
        {"_id": 0}
    ).sort("delegated_at", -1).limit(limit).to_list(limit)
    
    return {
        "delegations": delegations,
        "total": len(delegations)
    }


@router.get("/ratings")
async def get_quality_ratings(limit: int = 50):
    """
    View quality ratings issued by Agent Zero
    """
    if db is None:
        return {"ratings": []}
    
    ratings = await db.agent_zero_ratings.find(
        {},
        {"_id": 0}
    ).sort("rated_at", -1).limit(limit).to_list(limit)
    
    return {
        "ratings": ratings,
        "total": len(ratings)
    }


@router.get("/stats")
async def get_agent_zero_stats():
    """
    Agent Zero coordination statistics
    """
    if db is None:
        return {"status": "unavailable"}
    
    total_entities = await db.agent_zero_capabilities.count_documents({})
    total_delegations = await db.agent_zero_delegations.count_documents({})
    total_ratings = await db.agent_zero_ratings.count_documents({})
    
    # Get top entities by trust score
    top_entities = await db.agent_zero_capabilities.find(
        {},
        {"_id": 0, "name": 1, "entity_id": 1, "trust_score": 1, "success_rate": 1}
    ).sort("trust_score", -1).limit(5).to_list(5)
    
    return {
        "agent": "agent_zero",
        "role": "Universal Coordination System",
        "status": "active",
        "statistics": {
            "registered_entities": total_entities,
            "total_delegations": total_delegations,
            "quality_ratings_issued": total_ratings
        },
        "top_entities": top_entities,
        "description": "Agent Zero coordinates task delegation and maintains quality standards across the Federation"
    }
