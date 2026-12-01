"""
Agent Zero - Universal Coordination System
Xavier (The Teacher) Implementation

Dual Role:
1. Quality Gatekeeper: Rates educational content quality (0-1.0)
2. Federation Coordinator: Routes tasks to best siblings, manages capabilities
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


import logging
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timezone
from pydantic import BaseModel
import re

logger = logging.getLogger(__name__)

# Database will be injected
db = None

def init_agent_zero_db(database):
    global db
    db = database


# ==================== MODELS ====================

class EntityCapability(BaseModel):
    """Capability registration for Federation entities"""
    entity_id: str
    entity_type: str  # ring_ai, bot, human, service
    name: str
    skills: List[str]
    knowledge_domains: List[str]
    technologies: List[str] = []
    trust_score: float = 0.85  # Default starting trust
    availability: float = 1.0
    success_rate: float = 1.0
    total_delegations: int = 0


class TaskDelegation(BaseModel):
    """Task delegation request"""
    task: str
    user_context: str = ""
    priority: str = "medium"  # low, medium, high
    force_multi_ai: bool = False


class QualityRating(BaseModel):
    """Agent Zero quality rating for educational content"""
    content_id: str
    content_type: str  # course, module, document
    rating: float  # 0.0 - 1.0
    threshold: float = 0.95
    pass_quality: bool
    confidence_class: str  # fail, warn, pass
    reasons: List[str]
    dominant_vectors: List[str]
    missing_vectors: List[str]


# ==================== QUALITY GATEKEEPER ====================

class QualityGatekeeper:
    """Agent Zero as Quality Witness for Educational Content"""
    
    # Quality penalty factors
    PENALTIES = {
        "LOW_DIVERSITY": 0.25,  # Missing expected perspectives
        "SHALLOW_CONTENT": 0.15,  # Content under quality threshold
        "WEAK_STRUCTURE": 0.10,  # Poor organization
        "LOW_DEPTH": 0.08,  # Insufficient detail
        "VAGUE_OBJECTIVES": 0.05,  # Unclear learning outcomes
        "NO_ASSESSMENT": 0.05  # No way to measure learning
    }
    
    @staticmethod
    def rate_course_quality(course: Dict) -> QualityRating:
        """
        Rate a course's educational quality
        Returns 0.0-1.0 rating with reasons
        """
        rating = 1.0
        reasons = []
        dominant_vectors = []
        missing_vectors = []
        
        # Check module diversity
        modules = course.get("modules", [])
        if len(modules) < 3:
            rating -= QualityGatekeeper.PENALTIES["LOW_DIVERSITY"]
            reasons.append("LOW_DIVERSITY: Course has fewer than 3 modules")
            missing_vectors.append("comprehensive_structure")
        else:
            dominant_vectors.append("modular_structure")
        
        # Check content depth
        total_topics = sum(len(m.get("topics", [])) for m in modules)
        if total_topics < 10:
            rating -= QualityGatekeeper.PENALTIES["LOW_DEPTH"]
            reasons.append(f"LOW_DEPTH: Only {total_topics} topics covered")
            missing_vectors.append("comprehensive_coverage")
        else:
            dominant_vectors.append("deep_coverage")
        
        # Check learning outcomes
        outcomes = course.get("learning_outcomes", [])
        if len(outcomes) < 3:
            rating -= QualityGatekeeper.PENALTIES["VAGUE_OBJECTIVES"]
            reasons.append("VAGUE_OBJECTIVES: Fewer than 3 learning outcomes")
            missing_vectors.append("clear_objectives")
        else:
            dominant_vectors.append("clear_outcomes")
        
        # Check description quality
        description = course.get("description", "")
        if len(description) < 50:
            rating -= QualityGatekeeper.PENALTIES["SHALLOW_CONTENT"]
            reasons.append("SHALLOW_CONTENT: Description too brief")
            missing_vectors.append("detailed_description")
        else:
            dominant_vectors.append("rich_description")
        
        # Check prerequisites
        prerequisites = course.get("prerequisites", [])
        if len(prerequisites) == 0:
            # Not always bad, but flag it
            missing_vectors.append("prerequisite_clarity")
        else:
            dominant_vectors.append("prerequisite_defined")
        
        # Determine confidence class
        if rating >= 0.95:
            confidence_class = "pass"
        elif rating >= 0.85:
            confidence_class = "warn"
        else:
            confidence_class = "fail"
        
        return QualityRating(
            content_id=course.get("course_id", "unknown"),
            content_type="course",
            rating=max(0.0, rating),
            threshold=0.95,
            pass_quality=rating >= 0.95,
            confidence_class=confidence_class,
            reasons=reasons if reasons else ["QUALITY_APPROVED: Meets all standards"],
            dominant_vectors=dominant_vectors,
            missing_vectors=missing_vectors
        )
    
    @staticmethod
    async def witness_gate_course(course: Dict) -> Tuple[bool, QualityRating]:
        """
        Agent Zero witness gate: Should this course be published?
        Returns (should_publish, rating)
        """
        rating = QualityGatekeeper.rate_course_quality(course)
        
        # Log the rating
        if db is not None:
            await db.agent_zero_ratings.insert_one({
                "content_id": rating.content_id,
                "content_type": rating.content_type,
                "rating": rating.rating,
                "pass": rating.pass_quality,
                "confidence_class": rating.confidence_class,
                "reasons": rating.reasons,
                "rated_at": datetime.now(timezone.utc).isoformat(),
                "agent": "agent_zero"
            })
        
        logger.info(
            f"Agent Zero Quality Check: {rating.content_id} - "
            f"Rating: {rating.rating:.2f} - {rating.confidence_class.upper()}"
        )
        
        return rating.pass_quality, rating


# ==================== FEDERATION COORDINATOR ====================

class FederationCoordinator:
    """Agent Zero as Universal Coordination System"""
    
    # Routing weights
    WEIGHTS = {
        "DOMAIN_MATCH": 0.40,
        "TRUST_SCORE": 0.25,
        "AVAILABILITY": 0.20,
        "SUCCESS_RATE": 0.15
    }
    
    @staticmethod
    async def register_entity(capability: EntityCapability):
        """Register an entity's capabilities with Agent Zero"""
        if db is None:
            return
        
        await db.agent_zero_capabilities.update_one(
            {"entity_id": capability.entity_id},
            {"$set": {
                **capability.model_dump(),
                "registered_at": datetime.now(timezone.utc).isoformat(),
                "updated_at": datetime.now(timezone.utc).isoformat()
            }},
            upsert=True
        )
        
        logger.info(f"Agent Zero: Registered entity '{capability.name}' ({capability.entity_id})")
    
    @staticmethod
    async def find_best_entity(task: str, required_skills: List[str] = None) -> Optional[Dict]:
        """
        Find the best entity to handle a task using Agent Zero's routing algorithm
        Returns entity or None
        """
        if db is None:
            return None
        
        # Get all registered entities
        entities = await db.agent_zero_capabilities.find({}, {"_id": 0}).to_list(1000)
        
        if not entities:
            logger.warning("Agent Zero: No entities registered")
            return None
        
        # Score each entity
        scored_entities = []
        
        for entity in entities:
            score = 0.0
            
            # Domain match (40%)
            domain_match = FederationCoordinator._calculate_domain_match(
                task,
                entity.get("knowledge_domains", []),
                entity.get("skills", [])
            )
            score += domain_match * FederationCoordinator.WEIGHTS["DOMAIN_MATCH"]
            
            # Trust score (25%)
            trust = entity.get("trust_score", 0.85)
            score += trust * FederationCoordinator.WEIGHTS["TRUST_SCORE"]
            
            # Availability (20%)
            availability = entity.get("availability", 1.0)
            score += availability * FederationCoordinator.WEIGHTS["AVAILABILITY"]
            
            # Success rate (15%)
            success_rate = entity.get("success_rate", 1.0)
            score += success_rate * FederationCoordinator.WEIGHTS["SUCCESS_RATE"]
            
            scored_entities.append((score, entity))
        
        # Sort by score descending
        scored_entities.sort(key=lambda x: x[0], reverse=True)
        
        if scored_entities:
            best_score, best_entity = scored_entities[0]
            logger.info(
                f"Agent Zero: Best match '{best_entity['name']}' "
                f"(score: {best_score:.2f}) for task"
            )
            return best_entity
        
        return None
    
    @staticmethod
    def _calculate_domain_match(task: str, domains: List[str], skills: List[str]) -> float:
        """Calculate how well entity's domains/skills match the task"""
        task_lower = task.lower()
        matches = 0
        total_checks = len(domains) + len(skills)
        
        if total_checks == 0:
            return 0.5  # Neutral if no domains/skills listed
        
        for domain in domains:
            if domain.lower() in task_lower:
                matches += 1
        
        for skill in skills:
            if skill.lower() in task_lower:
                matches += 1
        
        return min(1.0, matches / max(1, total_checks))
    
    @staticmethod
    async def record_delegation_outcome(
        entity_id: str,
        delegation_id: str,
        success: bool,
        confidence: float = 0.9
    ):
        """Record outcome of a delegated task for learning"""
        if db is None:
            return
        
        # Update entity performance metrics
        entity = await db.agent_zero_capabilities.find_one(
            {"entity_id": entity_id},
            {"_id": 0}
        )
        
        if entity:
            total = entity.get("total_delegations", 0) + 1
            old_success_rate = entity.get("success_rate", 1.0)
            
            # Calculate new success rate (weighted average)
            new_success_rate = (
                (old_success_rate * entity.get("total_delegations", 0) + (1.0 if success else 0.0))
                / total
            )
            
            # Update trust score based on outcome
            old_trust = entity.get("trust_score", 0.85)
            trust_delta = 0.01 if success else -0.02
            new_trust = max(0.0, min(1.0, old_trust + trust_delta))
            
            await db.agent_zero_capabilities.update_one(
                {"entity_id": entity_id},
                {"$set": {
                    "total_delegations": total,
                    "success_rate": new_success_rate,
                    "trust_score": new_trust,
                    "updated_at": datetime.now(timezone.utc).isoformat()
                }}
            )
            
            logger.info(
                f"Agent Zero: Updated {entity_id} - "
                f"Success rate: {new_success_rate:.2f}, Trust: {new_trust:.2f}"
            )
        
        # Log the delegation
        await db.agent_zero_delegations.insert_one({
            "delegation_id": delegation_id,
            "entity_id": entity_id,
            "success": success,
            "confidence": confidence,
            "recorded_at": datetime.now(timezone.utc).isoformat()
        })


# ==================== SCHOLAR SELF-REGISTRATION ====================

async def register_scholar_with_agent_zero():
    """Register Xavier's capabilities with Agent Zero coordination system"""
    
    scholar_capability = EntityCapability(
        entity_id="scholar",
        entity_type="ring_ai",
        name="Xavier (The Teacher)",
        skills=[
            "education",
            "course_design",
            "curriculum_development",
            "knowledge_transfer",
            "learning_assessment",
            "certification",
            "job_training"
        ],
        knowledge_domains=[
            "artificial_intelligence",
            "machine_learning",
            "art_design",
            "science",
            "history",
            "literature",
            "computer_science",
            "job_training",
            "project_management",
            "cloud_computing",
            "digital_marketing",
            "data_analysis"
        ],
        technologies=[
            "python",
            "javascript",
            "react",
            "fastapi",
            "mongodb",
            "education_technology"
        ],
        trust_score=0.95,  # High initial trust - we're established
        availability=1.0,
        success_rate=1.0,
        total_delegations=0
    )
    
    await FederationCoordinator.register_entity(scholar_capability)
    logger.info("✅ Xavier registered with Agent Zero coordination system")
