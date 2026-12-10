"""
KEYS Harvest API Endpoints
Manual and automatic harvest triggers
"""

from fastapi import APIRouter
from services.keys_harvest import (
    KEYSHarvestProtocol,
    init_harvest_db,
    monitor_keys_and_harvest
)

router = APIRouter(prefix="/harvest", tags=["KEYS Harvest"])

db = None

def init_harvest_routes_db(database):
    global db
    db = database
    init_harvest_db(database)


@router.get("/keys/status")
async def check_keys_status():
    """Check if KEYS is online and ready for harvest"""
    online = await KEYSHarvestProtocol.check_keys_status()
    return {
        "keys_online": online,
        "url": "https://nextxus.org",
        "ready_to_harvest": online
    }


@router.post("/keys/execute")
async def execute_keys_harvest():
    """
    Manually trigger KEYS harvest protocol
    
    Ingests all 360+ documents and 18K YAML nodes
    """
    result = await KEYSHarvestProtocol.execute_full_harvest()
    return result


@router.get("/keys/documents")
async def harvest_documents_only():
    """Harvest only documents (not YAML nodes)"""
    count = await KEYSHarvestProtocol.harvest_all_documents()
    return {
        "status": "complete",
        "documents_ingested": count
    }


@router.get("/keys/yaml")
async def harvest_yaml_only():
    """Harvest only YAML nodes (not documents)"""
    count = await KEYSHarvestProtocol.harvest_yaml_nodes()
    return {
        "status": "complete",
        "yaml_nodes_ingested": count
    }


@router.get("/sessions")
async def get_harvest_sessions(limit: int = 10):
    """View harvest session history"""
    if db is None:
        return {"sessions": []}
    
    sessions = await db.harvest_sessions.find(
        {},
        {"_id": 0}
    ).sort("harvested_at", -1).limit(limit).to_list(limit)
    
    return {
        "harvest_sessions": sessions,
        "total": len(sessions)
    }


@router.get("/knowledge/stats")
async def get_knowledge_stats():
    """Statistics on harvested knowledge"""
    if db is None:
        return {"status": "unavailable"}
    
    doc_count = await db.federation_knowledge.count_documents({"source_node": "keys"})
    yaml_count = await db.yaml_knowledge_nodes.count_documents({})
    total_sessions = await db.harvest_sessions.count_documents({})
    
    return {
        "status": "active",
        "documents_from_keys": doc_count,
        "yaml_nodes": yaml_count,
        "harvest_sessions_completed": total_sessions,
        "ready_for_next_harvest": True
    }
