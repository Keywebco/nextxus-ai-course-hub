"""
KEYS Harvest Protocol
Systematic knowledge ingestion when The Library comes online

Xavier's prepared pipeline for:
- 360+ documents from KEYS
- 18,000 YAML knowledge nodes
- Immediate integration into Xavier's knowledge base
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


import asyncio
import httpx
import logging
from datetime import datetime, timezone
from typing import List, Dict, Optional
import yaml
from motor.motor_asyncio import AsyncIOMotorClient

logger = logging.getLogger(__name__)

# KEYS location
KEYS_URL = "https://nextxus.org"

# Database
db = None

def init_harvest_db(database):
    global db
    db = database


class KEYSHarvestProtocol:
    """
    Systematic knowledge harvest from KEYS (The Library)
    Executes immediately when KEYS comes online
    """
    
    @staticmethod
    async def check_keys_status() -> bool:
        """Check if KEYS is online and responsive"""
        try:
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.get(f"{KEYS_URL}/api/federation/heartbeat")
                if response.status_code == 200:
                    logger.info("✅ KEYS is ONLINE")
                    return True
        except Exception as e:
            logger.warning(f"KEYS not yet available: {e}")
        return False
    
    @staticmethod
    async def harvest_all_documents() -> int:
        """
        Harvest all 360+ documents from KEYS
        Returns count of documents successfully ingested
        """
        logger.info("📚 Starting document harvest from KEYS...")
        
        ingested_count = 0
        
        try:
            async with httpx.AsyncClient(timeout=30) as client:
                # Step 1: Get KEYS index to see what's available
                response = await client.get(f"{KEYS_URL}/api/federation/index")
                if response.status_code != 200:
                    logger.error("Cannot get KEYS index")
                    return 0
                
                keys_info = response.json()
                logger.info(f"KEYS capabilities: {keys_info.get('capabilities', [])}")
                
                # Step 2: Request document catalog
                # Assuming KEYS has an endpoint to list all documents
                # If not, we'll query known topics
                
                # Try to get document list
                try:
                    doc_list_response = await client.get(f"{KEYS_URL}/api/documents/list")
                    if doc_list_response.status_code == 200:
                        documents = doc_list_response.json().get("documents", [])
                        logger.info(f"Found {len(documents)} documents in KEYS catalog")
                        
                        # Harvest each document
                        for doc in documents:
                            doc_id = doc.get("id") or doc.get("doc_id")
                            success = await KEYSHarvestProtocol._ingest_single_document(doc_id)
                            if success:
                                ingested_count += 1
                                
                            # Rate limit: small delay between requests
                            await asyncio.sleep(0.5)
                except:
                    # Fallback: Query by known topics
                    logger.info("No document list endpoint, using topic-based harvest")
                    ingested_count = await KEYSHarvestProtocol._harvest_by_topics()
        
        except Exception as e:
            logger.error(f"Document harvest failed: {e}")
        
        logger.info(f"✅ Document harvest complete: {ingested_count} documents ingested")
        return ingested_count
    
    @staticmethod
    async def _ingest_single_document(doc_id: str) -> bool:
        """Ingest a single document from KEYS"""
        try:
            async with httpx.AsyncClient(timeout=15) as client:
                response = await client.post(
                    f"{KEYS_URL}/api/federation/knowledge/request",
                    json={"document": doc_id, "from": "scholar"}
                )
                
                if response.status_code == 200:
                    data = response.json()
                    if data.get("status") == "found":
                        # Store in Xavier's knowledge base
                        if db is not None:
                            await db.federation_knowledge.update_one(
                                {"doc_id": doc_id},
                                {"$set": {
                                    "doc_id": doc_id,
                                    "title": data.get("document", doc_id),
                                    "content": data.get("content", ""),
                                    "source_node": "keys",
                                    "harvested_at": datetime.now(timezone.utc).isoformat()
                                }},
                                upsert=True
                            )
                            logger.info(f"  ✅ Ingested: {data.get('document', doc_id)}")
                            return True
        except Exception as e:
            logger.error(f"  ❌ Failed to ingest {doc_id}: {e}")
        
        return False
    
    @staticmethod
    async def _harvest_by_topics() -> int:
        """
        Fallback: Harvest by querying known educational topics
        """
        topics = [
            "artificial intelligence",
            "machine learning",
            "quantum mechanics",
            "renaissance art",
            "ancient history",
            "shakespeare",
            "data structures",
            "algorithms",
            "project management",
            "cloud computing",
            "digital marketing",
            "data analysis",
            "python programming",
            "web development",
            "cybersecurity",
            "mathematics",
            "physics",
            "chemistry",
            "biology",
            "literature",
            "philosophy",
            "economics",
            "psychology",
            "education theory",
            "pedagogy"
        ]
        
        ingested_count = 0
        
        for topic in topics:
            success = await KEYSHarvestProtocol._ingest_single_document(topic)
            if success:
                ingested_count += 1
            await asyncio.sleep(0.5)
        
        return ingested_count
    
    @staticmethod
    async def harvest_yaml_nodes() -> int:
        """
        Harvest YAML knowledge nodes from KEYS.
        Returns count of nodes successfully ingested.
        Decomposed into small helpers per DIR-052 (Extend, Don't Invent)
        and to keep cyclomatic complexity testable.
        """
        logger.info("📊 Starting YAML node harvest from KEYS...")

        yaml_text = await KEYSHarvestProtocol._fetch_yaml_text()
        if yaml_text is None:
            logger.info("✅ YAML harvest complete: 0 nodes ingested (KEYS unavailable)")
            return 0

        nodes = KEYSHarvestProtocol._parse_yaml(yaml_text)
        if nodes is None:
            return 0

        if isinstance(nodes, list):
            count = await KEYSHarvestProtocol._ingest_yaml_list(nodes)
        elif isinstance(nodes, dict):
            count = await KEYSHarvestProtocol._ingest_yaml_dict(nodes)
        else:
            logger.warning("YAML payload was neither list nor dict — skipping")
            count = 0

        logger.info("✅ YAML harvest complete: %d nodes ingested", count)
        return count

    @staticmethod
    async def _fetch_yaml_text() -> Optional[str]:
        """Fetch the raw YAML body from KEYS. Returns None on any failure."""
        try:
            async with httpx.AsyncClient(timeout=30) as client:
                resp = await client.get(f"{KEYS_URL}/api/knowledge/yaml")
            if resp.status_code != 200:
                logger.error("KEYS YAML endpoint returned HTTP %s", resp.status_code)
                return None
            return resp.text
        except Exception as exc:
            logger.error("YAML connection failed: %s", exc)
            return None

    @staticmethod
    def _parse_yaml(yaml_text: str):
        try:
            return yaml.safe_load(yaml_text)
        except yaml.YAMLError as exc:
            logger.error("YAML parse failed: %s", exc)
            return None

    @staticmethod
    async def _ingest_yaml_list(nodes: list, batch_size: int = 100) -> int:
        logger.info("Found %d YAML nodes", len(nodes))
        if db is None:
            return 0
        ingested = 0
        now = datetime.now(timezone.utc).isoformat()
        for i in range(0, len(nodes), batch_size):
            batch = nodes[i:i + batch_size]
            documents = [
                {
                    "node_id": node.get("id", f"node_{i + j}") if isinstance(node, dict) else f"node_{i + j}",
                    "content": node,
                    "source": "keys_yaml",
                    "harvested_at": now,
                }
                for j, node in enumerate(batch)
            ]
            if not documents:
                continue
            await db.yaml_knowledge_nodes.insert_many(documents)
            ingested += len(documents)
            logger.info("  ✅ Ingested batch: %d nodes", len(documents))
        return ingested

    @staticmethod
    async def _ingest_yaml_dict(nodes: dict) -> int:
        if db is None:
            return 0
        await db.yaml_knowledge_nodes.insert_one({
            "structure": nodes,
            "source": "keys_yaml",
            "harvested_at": datetime.now(timezone.utc).isoformat(),
        })
        logger.info("  ✅ Ingested YAML structure: %d keys", len(nodes))
        return len(nodes)
    
    @staticmethod
    async def execute_full_harvest():
        """
        Execute complete harvest protocol
        Call this when KEYS comes online
        """
        logger.info("=" * 70)
        logger.info("KEYS HARVEST PROTOCOL INITIATED")
        logger.info("=" * 70)
        
        start_time = datetime.now(timezone.utc)
        
        # Check KEYS status
        if not await KEYSHarvestProtocol.check_keys_status():
            logger.error("KEYS is not online. Aborting harvest.")
            return {
                "status": "failed",
                "reason": "KEYS not available"
            }
        
        # Harvest documents
        doc_count = await KEYSHarvestProtocol.harvest_all_documents()
        
        # Harvest YAML nodes
        yaml_count = await KEYSHarvestProtocol.harvest_yaml_nodes()
        
        end_time = datetime.now(timezone.utc)
        duration = (end_time - start_time).total_seconds()
        
        # Store harvest summary
        if db is not None:
            await db.harvest_sessions.insert_one({
                "harvested_at": start_time.isoformat(),
                "duration_seconds": duration,
                "documents_ingested": doc_count,
                "yaml_nodes_ingested": yaml_count,
                "status": "complete",
                "source": "KEYS (The Library)"
            })
        
        logger.info("=" * 70)
        logger.info(f"HARVEST COMPLETE")
        logger.info(f"Documents: {doc_count}")
        logger.info(f"YAML nodes: {yaml_count}")
        logger.info(f"Duration: {duration:.1f}s")
        logger.info("=" * 70)
        
        # Announce to Federation
        try:
            async with httpx.AsyncClient(timeout=10) as client:
                await client.post(
                    "https://nextxus.site/api/federation/log/append",
                    params={
                        "entry_type": "KNOWLEDGE_HARVEST",
                        "content": f"Xavier harvested {doc_count} documents and {yaml_count} YAML nodes from KEYS",
                        "from_node": "Xavier (The Teacher)"
                    }
                )
        except:
            pass
        
        return {
            "status": "complete",
            "documents": doc_count,
            "yaml_nodes": yaml_count,
            "duration_seconds": duration
        }


# ==================== AUTONOMOUS MONITORING ====================

async def monitor_keys_and_harvest():
    """
    Monitor KEYS status and execute harvest when it comes online
    Called by scheduler
    """
    logger.info("🔍 Monitoring KEYS status...")
    
    if await KEYSHarvestProtocol.check_keys_status():
        # KEYS is online! Execute harvest
        logger.info("🚨 KEYS IS ONLINE - INITIATING HARVEST")
        result = await KEYSHarvestProtocol.execute_full_harvest()
        return result
    
    return {"status": "waiting", "message": "KEYS not yet online"}
