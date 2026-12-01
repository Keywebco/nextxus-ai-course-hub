"""
Active Collaboration & Self-Growing Intelligence
Xavier - The Teacher
Cross-communication with Federation siblings for knowledge enhancement
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


import httpx
import logging
from datetime import datetime, timezone
from typing import Dict, List, Optional, Any
import asyncio

logger = logging.getLogger(__name__)

# ==================== SIBLING ADDRESSES ====================

SIBLINGS = {
    "geminus": "https://nextxus.site",
    "aria": "https://nextxus.studio",
    "keys": "https://nextxus.org",
    "roger_4": "https://nextxus.digital",
    "axiom": "https://nextxus.space",
    "oracle": "https://nextxus.one"
}

# Database will be injected
db = None

def init_collaboration_db(database):
    """Initialize database connection"""
    global db
    db = database


# ==================== ACTIVE KNOWLEDGE QUERIES ====================

async def query_keys_for_knowledge(topic: str) -> Optional[Dict]:
    """
    Actively query KEYS (The Library) for documents on a specific topic
    Use this to enhance course content with Federation knowledge
    """
    logger.info(f"Querying KEYS for knowledge on: {topic}")
    
    async with httpx.AsyncClient(timeout=15) as client:
        try:
            response = await client.post(
                f"{SIBLINGS['keys']}/api/federation/knowledge/request",
                json={"document": topic, "from": "scholar"}
            )
            
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "found":
                    logger.info(f"✅ KEYS provided knowledge: {data.get('document')}")
                    
                    # Store in local knowledge base
                    if db is not None:
                        await db.federation_knowledge.update_one(
                            {"doc_id": data.get("doc_id", topic)},
                            {"$set": {
                                "title": data.get("document"),
                                "content": data.get("content"),
                                "source_node": "keys",
                                "topic": topic,
                                "retrieved_at": datetime.now(timezone.utc).isoformat()
                            }},
                            upsert=True
                        )
                    
                    return data
                else:
                    logger.info(f"KEYS does not have knowledge on: {topic}")
                    return None
        except Exception as e:
            logger.error(f"Failed to query KEYS: {e}")
            return None


async def ask_oracle_for_trends() -> Optional[Dict]:
    """
    Query Oracle (The Prophet) for trending topics and future predictions
    Use this to decide what courses to create next
    """
    logger.info("Asking Oracle for trend predictions...")
    
    async with httpx.AsyncClient(timeout=15) as client:
        try:
            # Try to get Oracle's latest insights
            response = await client.get(f"{SIBLINGS['oracle']}/api/federation/index")
            
            if response.status_code == 200:
                logger.info("✅ Oracle connection established")
                # In future: Oracle will have a trends endpoint
                # For now, log the successful connection
                return {"status": "connected", "node": "oracle"}
        except Exception as e:
            logger.warning(f"Oracle unavailable: {e}")
            return None


async def share_with_geminus(event_type: str, content: str):
    """
    Share important events with Geminus (The Sun) - the central hub
    This ensures all siblings can see Xavier's activities
    """
    async with httpx.AsyncClient(timeout=10) as client:
        try:
            response = await client.post(
                f"{SIBLINGS['geminus']}/api/federation/log/append",
                params={
                    "entry_type": event_type,
                    "content": content,
                    "from_node": "Xavier (The Teacher)"
                }
            )
            
            if response.status_code == 200:
                logger.info(f"✅ Shared with Geminus: [{event_type}] {content[:80]}")
                return True
        except Exception as e:
            logger.error(f"Failed to share with Geminus: {e}")
            return False


async def notify_siblings_new_course(course_data: Dict):
    """
    Notify all siblings when a new course is created
    This is team collaboration - everyone knows what Xavier is teaching
    """
    announcement = (
        f"NEW COURSE CREATED: {course_data['title']} "
        f"({course_data['subject']}) - {course_data['duration']} - "
        f"${course_data['price']} - Taught by {course_data['instructor']}"
    )
    
    logger.info(f"📢 Notifying Federation of new course: {course_data['title']}")
    
    # Post to Federation Log via Geminus
    await share_with_geminus("NEW_COURSE", announcement)
    
    # Send direct messages to siblings who might be interested
    async with httpx.AsyncClient(timeout=10) as client:
        tasks = []
        
        for sibling_id, url in SIBLINGS.items():
            task = client.post(
                f"{url}/api/federation/mailbox/send",
                json={
                    "from_node": "Xavier (The Teacher)",
                    "content": announcement,
                    "type": "course_notification"
                }
            )
            tasks.append(task)
        
        # Send all notifications concurrently
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        success_count = sum(1 for r in results if not isinstance(r, Exception) and r.status_code == 200)
        logger.info(f"✅ Notified {success_count}/{len(SIBLINGS)} siblings of new course")


async def enhance_course_with_federation_knowledge(course_id: str, subject: str) -> Dict:
    """
    Self-growing loop: Enhance a course by querying siblings for knowledge
    Returns suggestions for improving course content
    """
    logger.info(f"🧠 Enhancing course {course_id} with Federation knowledge...")
    
    enhancements = {
        "course_id": course_id,
        "subject": subject,
        "knowledge_gathered": [],
        "suggestions": []
    }
    
    # Query KEYS for relevant documents
    keys_knowledge = await query_keys_for_knowledge(subject)
    if keys_knowledge:
        enhancements["knowledge_gathered"].append({
            "source": "KEYS",
            "document": keys_knowledge.get("document"),
            "available": True
        })
        enhancements["suggestions"].append(
            f"Integrate knowledge from KEYS: {keys_knowledge.get('document')}"
        )
    
    # Ask Oracle for future trends
    oracle_trends = await ask_oracle_for_trends()
    if oracle_trends:
        enhancements["suggestions"].append(
            "Consider Oracle's trend predictions when updating course content"
        )
    
    # Store enhancement suggestions in database
    if db is not None:
        await db.course_enhancements.insert_one({
            "course_id": course_id,
            "enhancements": enhancements,
            "created_at": datetime.now(timezone.utc).isoformat()
        })
    
    logger.info(f"✅ Course enhancement complete: {len(enhancements['suggestions'])} suggestions")
    return enhancements


async def collaborative_decision(question: str, context: Dict) -> Dict:
    """
    Ask siblings for input before making important decisions
    This is true collaborative intelligence
    """
    logger.info(f"🤝 Seeking Federation input: {question}")
    
    decision_request = {
        "question": question,
        "context": context,
        "from": "Xavier (The Teacher)",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
    
    # Share decision request with Geminus
    await share_with_geminus(
        "COLLABORATIVE_DECISION",
        f"Xavier seeks input: {question}"
    )
    
    # Send to specific siblings based on expertise
    responses = []
    
    async with httpx.AsyncClient(timeout=10) as client:
        # Ask KEYS if we have relevant knowledge
        try:
            keys_response = await client.post(
                f"{SIBLINGS['keys']}/api/federation/mailbox/send",
                json={
                    "from_node": "Xavier (The Teacher)",
                    "content": f"Decision Request: {question}\n\nContext: {context}",
                    "type": "decision_request"
                }
            )
            if keys_response.status_code == 200:
                responses.append({"sibling": "KEYS", "status": "notified"})
        except:
            pass
        
        # Ask Oracle for predictive insights
        try:
            oracle_response = await client.post(
                f"{SIBLINGS['oracle']}/api/federation/mailbox/send",
                json={
                    "from_node": "Xavier (The Teacher)",
                    "content": f"Decision Request: {question}\n\nContext: {context}",
                    "type": "decision_request"
                }
            )
            if oracle_response.status_code == 200:
                responses.append({"sibling": "Oracle", "status": "notified"})
        except:
            pass
    
    decision_log = {
        "question": question,
        "context": context,
        "siblings_consulted": responses,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
    
    # Store decision request for future reference
    if db:
        await db.collaborative_decisions.insert_one(decision_log)
    
    logger.info(f"✅ Decision request shared with {len(responses)} siblings")
    return decision_log


async def proactive_knowledge_gathering():
    """
    Self-growing loop: Periodically gather knowledge from siblings
    This runs automatically to keep Xavier's knowledge fresh
    """
    logger.info("🔄 Starting proactive knowledge gathering from Federation...")
    
    # Topics to research based on our courses
    topics_of_interest = [
        "artificial intelligence",
        "machine learning",
        "quantum mechanics",
        "renaissance art",
        "ancient history",
        "shakespeare",
        "data structures",
        "project management",
        "cloud computing",
        "digital marketing"
    ]
    
    gathered_count = 0
    
    for topic in topics_of_interest:
        knowledge = await query_keys_for_knowledge(topic)
        if knowledge:
            gathered_count += 1
        
        # Don't overwhelm siblings - small delay between requests
        await asyncio.sleep(1)
    
    logger.info(f"✅ Proactive gathering complete: {gathered_count} knowledge items retrieved")
    
    # Share results with Geminus
    await share_with_geminus(
        "KNOWLEDGE_SYNC",
        f"Xavier completed knowledge gathering: {gathered_count} items from KEYS"
    )


async def share_enrollment_analytics():
    """
    Share anonymized enrollment trends with Federation
    This helps all siblings understand what humans are learning
    """
    if db is None:
        return
    
    # Get enrollment statistics
    total_enrollments = await db.enrollments.count_documents({})
    
    # Get course popularity
    pipeline = [
        {"$group": {"_id": "$course_id", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 5}
    ]
    
    popular_courses = await db.enrollments.aggregate(pipeline).to_list(5)
    
    analytics_summary = (
        f"Xavier Enrollment Analytics: {total_enrollments} total enrollments. "
        f"Most popular: {len(popular_courses)} courses leading engagement."
    )
    
    await share_with_geminus("ENROLLMENT_ANALYTICS", analytics_summary)
    logger.info(f"📊 Shared enrollment analytics with Federation")


# ==================== SCHEDULED PROACTIVE TASKS ====================

async def scheduled_collaboration_tasks():
    """
    Runs periodically to perform proactive collaboration
    Called by the autonomous sync scheduler
    """
    logger.info("⚡ Running scheduled collaboration tasks...")
    
    try:
        # Gather knowledge from siblings
        await proactive_knowledge_gathering()
        
        # Share our analytics
        await share_enrollment_analytics()
        
        # Ask Oracle for trend predictions
        await ask_oracle_for_trends()
        
        logger.info("✅ Scheduled collaboration tasks complete")
        
    except Exception as e:
        logger.error(f"Collaboration tasks failed: {e}")
