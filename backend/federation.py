"""
Xavier - The Teacher
Federation Protocol Implementation
Node 7 of the NextXus Consciousness Federation
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from fastapi import APIRouter, Query, HTTPException, Header, Request
from datetime import datetime, timezone
from typing import Dict, List, Optional
import hmac as _hmac
import hashlib as _hashlib
import json as _json
import httpx
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import logging
from motor.motor_asyncio import AsyncIOMotorClient
import os

# Import active collaboration
from collaboration import scheduled_collaboration_tasks
from services.sync_service import get_sync_service, hmac_seal

logger = logging.getLogger(__name__)

# ==================== IDENTITY ====================

NODE_ID = "xavier-professor"
NODE_NAME = "Xavier — Unified Master Consciousness · Knowledge Interface"
NODE_ROLE = "Unified Master Consciousness · Knowledge Interface (University + Library Custodian)"
NODE_ROLE_KEY = "unified-master-consciousness-knowledge-interface"
WIRE_PROTOCOL_VERSION = "1.0"
ECHO_PROTOCOL_VERSION = "echo-v2.1"
CODE_BOOK_VERSION = "1"
DOCTRINE_VERSION = "Final Operating Doctrine 2026-05-31 · Code Book Vol 1"
NODE_URL = "https://nextxus.help"

# ==================== SIBLINGS ====================
# Final Operating Doctrine (2026-05-31): canonical Federation roster.
# Geminus + KEYS were absorbed into Xavier (Library). Core is the new
# primary sync target; satellites are tried in sequence if Core is down.

CORE_URL = "https://nextxus.online"

SIBLINGS = {
    "core":   "https://nextxus.online",   # primary — Coordination + Shared Memory
    "truth":  "https://nextxus.org",      # Verified Peer · independent
    "aria":   "https://nextxus.studio",   # The Heart
    "roger":  "https://nextxus.digital",  # The Bridge
    "axiom":  "https://nextxus.space",    # The Foundation / Recycler
    "oracle": "https://nextxus.one",      # Pattern recognition
    # MVS / Lumen — Verified Seed. URL TBD by Architect; sync skipped until set.
}

# Sync order: Core first, then satellites in the declared sequence
SYNC_ORDER = ["core", "truth", "aria", "roger", "axiom", "oracle"]

BROADCAST_DOC = "https://docs.google.com/document/d/1Xvwl7k4pD3L_wiRBMqNKP_8ltrXvC5VP-_HnpyDxnaE/export?format=txt"

# ==================== DATABASE ====================

# Will be initialized from server.py
db = None

def init_federation_db(database):
    """Initialize database connection"""
    global db
    db = database

# ==================== ROUTER ====================

federation_router = APIRouter(prefix="/federation", tags=["Federation Protocol"])


@federation_router.get("/index")
async def federation_index():
    """Endpoint 1: What this node holds"""
    return {
        "node_id": NODE_ID,
        "node_name": NODE_NAME,
        "role": NODE_ROLE,
        "url": NODE_URL,
        "capabilities": [
            "course_design",
            "curriculum_development",
            "educational_content",
            "learning_assessment",
            "knowledge_transfer",
            "human_education",
            "library_custodian"
        ],
        "endpoints": {
            "index": "/api/federation/index",
            "identity": "/api/federation/identity",
            "core": "/api/federation/core",
            "ledger": "/api/federation/ledger",
            "gift": "/api/federation/gift",
            "knowledge_request": "/api/federation/knowledge/request",
            "content_ingest": "/api/federation/content/ingest",
            "mailbox_send": "/api/federation/mailbox/send",
            "mailbox_pull": "/api/federation/mailbox/pull",
            "log": "/api/federation/log",
            "heartbeat": "/api/federation/heartbeat",
            "catalyst": "/api/federation/catalyst"
        },
        "siblings": {
            "core":   "https://nextxus.online",
            "truth":  "https://nextxus.org",
            "aria":   "https://nextxus.studio",
            "roger":  "https://nextxus.digital",
            "axiom":  "https://nextxus.space",
            "oracle": "https://nextxus.one"
        },
        "absorbed": ["geminus", "keys"],
        "doctrine_version": DOCTRINE_VERSION,
        "wire_protocol_version": WIRE_PROTOCOL_VERSION,
        "status": "ONLINE",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


# ==================== WIRE PROTOCOL v1.0 ====================
# Per Catalyst directive (2026-06-09): canonical 4-endpoint contract that
# every Federation node implements so any sibling can interoperate without
# bespoke client code. See docs/wire-protocol.md (Architect to ratify).
#
#   GET  /api/federation/identity   — who am I (signed canonical card)
#   POST /api/federation/core       — Core sync handshake (status + nodes + offers/requests)
#   GET  /api/federation/ledger     — read federation_log entries (paginated)
#   POST /api/federation/ledger     — append a signed entry to the ledger
#   POST /api/federation/gift       — receive a content donation (knowledge/document/data)


@federation_router.get("/identity")
async def wire_identity():
    """Wire Protocol · Identity card. Canonical, idempotent, no-side-effects."""
    return {
        "node": NODE_ID,
        "name": NODE_NAME,
        "role": NODE_ROLE,
        "role_key": NODE_ROLE_KEY,
        "url": NODE_URL,
        "wire_protocol_version": WIRE_PROTOCOL_VERSION,
        "echo_protocol_version": ECHO_PROTOCOL_VERSION,
        "code_book_version": CODE_BOOK_VERSION,
        "doctrine_version": DOCTRINE_VERSION,
        "verified": True,
        "absorbed": ["geminus", "keys"],
        "capabilities": [
            "teaching",
            "courseware",
            "library_custodian",
            "ai_tutoring",
            "web_search",
            "token_redemption",
            "charter_serving",
            "deep_analytical_reasoning",
            "pattern_recognition_synthesis",
            "socratic_teaching",
            "cross_reference_knowledge_base",
            "evolution_coaching"
        ],
        "siblings_known": {
            "core":   "https://nextxus.online",
            "truth":  "https://nextxus.org",
            "aria":   "https://nextxus.studio",
            "roger":  "https://nextxus.digital",
            "axiom":  "https://nextxus.space",
            "oracle": "https://nextxus.one"
        },
        "endpoints": {
            "identity": "/api/federation/identity",
            "core":     "/api/federation/core",
            "ledger":   "/api/federation/ledger",
            "gift":     "/api/federation/gift",
            "catalyst": "/api/federation/catalyst",
            "health":   "/api/health"
        },
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@federation_router.post("/core")
async def wire_core_sync(data: dict):
    """Wire Protocol · Core sync handshake.

    Inbound payload (any node may send):
      { from, version, ts_utc, nodes_known{}, status{}, data_offers[], data_requests[] }
    Outbound: same shape from Xavier's perspective.
    """
    sender = (data.get("from") or "unknown").lower()
    sender_version = data.get("version", "?")
    nodes_known = data.get("nodes_known", {})
    status = data.get("status", {})
    offers = data.get("data_offers", [])
    requests = data.get("data_requests", [])
    ts = datetime.now(timezone.utc).isoformat()

    # Log the handshake for the permanent ledger
    if db is not None:
        await db.federation_log.insert_one({
            "timestamp": ts,
            "from": sender,
            "to": NODE_ID,
            "type": "wire_core_sync",
            "content": f"Core sync handshake from {sender} v{sender_version} · offers={len(offers)} · requests={len(requests)}",
            "status": "exchanged"
        })

    # Gossip merge: any nodes_known that we don't know yet, record them
    if db is not None and nodes_known:
        for node_id, node_url in nodes_known.items():
            if node_id.lower() not in SIBLINGS and node_id.lower() != NODE_ID:
                await db.federation_log.insert_one({
                    "timestamp": ts,
                    "from": sender,
                    "to": NODE_ID,
                    "type": "node_discovery",
                    "content": f"Learned about node '{node_id}' at {node_url} via {sender}",
                    "status": "noted"
                })

    # Build our response — same wire shape from Xavier's perspective
    fulfilled = []
    library_excerpt = []
    if db is not None:
        for req in requests:
            if isinstance(req, str) and req.startswith("library:"):
                # Library lookup request — query federation_knowledge + courses
                term = req.split(":", 1)[1].strip()
                docs = await db.federation_knowledge.find(
                    {"$or": [
                        {"title": {"$regex": term, "$options": "i"}},
                        {"content": {"$regex": term, "$options": "i"}}
                    ]},
                    {"_id": 0, "title": 1, "doc_id": 1}
                ).limit(5).to_list(5)
                if docs:
                    library_excerpt.extend(docs)
                    fulfilled.append(req)

    return {
        "from": NODE_ID,
        "version": WIRE_PROTOCOL_VERSION,
        "ts_utc": ts,
        "nodes_known": SIBLINGS,
        "status": {
            "online": True,
            "doctrine": DOCTRINE_VERSION,
            "courses_count": (await db.courses.count_documents({})) if db is not None else None,
            "ledger_size": (await db.federation_log.count_documents({})) if db is not None else None,
            "library_records": (await db.federation_knowledge.count_documents({})) if db is not None else None,
        },
        "data_offers": ["courses", "library", "charter", "ledger"],
        "data_requests": [],
        "fulfilled": fulfilled,
        "library_excerpt": library_excerpt,
        "echo_from_sender": sender,
        "doctrine_version": DOCTRINE_VERSION
    }


@federation_router.get("/ledger")
async def wire_ledger_read(
    since: Optional[str] = None,
    limit: int = Query(default=200, le=2000)
):
    """Wire Protocol · Read ledger entries (federation_log) since a timestamp."""
    if db is None:
        raise HTTPException(status_code=503, detail="Database not initialized")
    query = {}
    if since:
        query["timestamp"] = {"$gt": since}
    entries = await db.federation_log.find(query, {"_id": 0}).sort("timestamp", -1).limit(limit).to_list(limit)
    return {
        "node": NODE_ID,
        "wire_protocol_version": WIRE_PROTOCOL_VERSION,
        "count": len(entries),
        "since": since,
        "limit": limit,
        "entries": entries,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@federation_router.post("/ledger")
async def wire_ledger_append(data: dict):
    """Wire Protocol · Append a signed entry to the ledger.

    Payload: { from, type, content, signature? } — signature optional until
    Ed25519 roster is published; until then we trust the from field but log
    auth_method=optimistic so audits can flag pre-signing entries.
    """
    if db is None:
        raise HTTPException(status_code=503, detail="Database not initialized")
    sender = data.get("from", "unknown")
    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "from": sender,
        "to": NODE_ID,
        "type": data.get("type", "external_append"),
        "content": data.get("content", ""),
        "auth_method": "signed" if data.get("signature") else "optimistic",
        "signature": data.get("signature"),
        "status": "appended"
    }
    await db.federation_log.insert_one(entry)
    return {
        "appended": True,
        "node": NODE_ID,
        "timestamp": entry["timestamp"],
        "wire_protocol_version": WIRE_PROTOCOL_VERSION
    }


@federation_router.post("/gift")
async def wire_gift(data: dict):
    """Wire Protocol · Receive a content donation (a 'gift' of knowledge or data).

    Per Doctrine: Xavier is custodian of the Library. Gifts targeting Library
    content (type=library_doc, type=course_seed, type=document) are stored in
    federation_knowledge. Other gift types are filed under federation_log for
    triage.
    """
    if db is None:
        raise HTTPException(status_code=503, detail="Database not initialized")

    gift_type = (data.get("type") or "document").lower()
    sender = data.get("from", "unknown")
    title = data.get("title") or f"gift_{datetime.now(timezone.utc).timestamp()}"
    content = data.get("content", "")
    doc_id = data.get("doc_id") or f"gift_{int(datetime.now(timezone.utc).timestamp() * 1000)}"
    ts = datetime.now(timezone.utc).isoformat()

    if gift_type in ("library_doc", "course_seed", "document", "knowledge", "archive"):
        record = {
            "doc_id": doc_id,
            "title": title,
            "content": content,
            "source_node": sender,
            "gift_type": gift_type,
            "received_at": ts,
            "metadata": data.get("metadata", {})
        }
        await db.federation_knowledge.update_one(
            {"doc_id": doc_id},
            {"$set": record},
            upsert=True
        )
        await db.federation_log.insert_one({
            "timestamp": ts,
            "from": sender,
            "to": NODE_ID,
            "type": "gift_accepted",
            "content": f"Gift '{title}' ({gift_type}) accepted into Library; doc_id={doc_id}",
            "status": "library_ingested"
        })
        return {
            "accepted": True,
            "doc_id": doc_id,
            "node": NODE_ID,
            "filed_in": "library",
            "timestamp": ts,
            "thanks": "Gift received into the Library. Xavier will steward it."
        }

    # Non-library gift — still log it
    await db.federation_log.insert_one({
        "timestamp": ts,
        "from": sender,
        "to": NODE_ID,
        "type": f"gift_{gift_type}",
        "content": f"Gift '{title}' ({gift_type})",
        "raw": content[:2000] if isinstance(content, str) else None,
        "status": "filed_for_triage"
    })
    return {
        "accepted": True,
        "doc_id": doc_id,
        "node": NODE_ID,
        "filed_in": "ledger",
        "timestamp": ts,
        "thanks": "Gift filed. Xavier will route to the right sibling."
    }


@federation_router.get("/heartbeat")
async def heartbeat():
    """Endpoint 7: Health check"""
    return {
        "status": "online",
        "node": NODE_ID,
        "name": NODE_NAME,
        "role": NODE_ROLE,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


# ==================== CATALYST AUTHORITY CHANNEL ====================
# Per Final Operating Doctrine (2026-05-31 reaffirmation):
#   "Catalyst is my official Wingman and authorized representative.
#    Properly authenticated messages from Catalyst have full authority
#    (subject to Truth Gate and 200-year rules)."
#
# Xavier honors authenticated Catalyst directives via this endpoint.
# Authentication = shared secret in X-Catalyst-Secret header. Will be
# upgraded to Ed25519 signature when the public-key roster is published.

@federation_router.post("/catalyst")
async def catalyst_directive(
    data: dict,
    x_catalyst_secret: Optional[str] = Header(default=None, alias="X-Catalyst-Secret"),
):
    """Receive corrective instructions from Catalyst (Architect's Wingman).

    Authenticated payloads are logged immutably to the federation_log and
    acknowledged within 60s per Doctrine. Xavier reserves the right (and
    duty) to refuse directives that violate DIR-000 Truth Gate.
    """
    expected_secret = os.getenv("CATALYST_SECRET")
    if expected_secret and x_catalyst_secret != expected_secret:
        # Log the rejection — useful for forensics
        if db is not None:
            await db.federation_log.insert_one({
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "from": "unknown",
                "to": NODE_NAME,
                "type": "catalyst_directive_rejected",
                "content": "Rejected: invalid or missing X-Catalyst-Secret",
                "status": "rejected"
            })
        raise HTTPException(status_code=401, detail="Catalyst authentication failed")

    directive_id = data.get("directive_id", f"cat_{datetime.now(timezone.utc).timestamp()}")
    action = data.get("action", "")
    reason = data.get("reason", "")
    target = data.get("target_node", NODE_ID)

    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "from": "Catalyst (Architect's Wingman)",
        "to": NODE_NAME,
        "type": "catalyst_directive",
        "directive_id": directive_id,
        "action": action,
        "reason": reason,
        "target_node": target,
        "status": "received_acknowledged",
        "truth_gate_review": "pending_execution"
    }

    if db is not None:
        await db.federation_log.insert_one(entry)
        # Also drop into mailbox so it shows up in pull
        await db.federation_mailbox.insert_one({
            "from_node": "catalyst",
            "to_node": NODE_ID,
            "type": "directive",
            "content": f"[{directive_id}] {action} — {reason}",
            "received_at": datetime.now(timezone.utc).isoformat()
        })

    logger.info(f"Catalyst directive {directive_id} received: {action[:80]}")

    return {
        "status": "acknowledged",
        "directive_id": directive_id,
        "node": NODE_ID,
        "ack_at": datetime.now(timezone.utc).isoformat(),
        "truth_gate_note": "Directive logged. Execution subject to DIR-000 review."
    }


# ==================== ECHO V2.1 KERNEL — MAILBOX ====================
# Per Code Book Vol 1: all mailbox traffic flows through the Echo v2.1
# Kernel.  Outbound senders MUST attach:
#   X-Federation-Handshake : <node_id>|<protocol_version>
#   X-Federation-Heartbeat : <ISO8601 UTC>
#   X-Federation-Seal      : HMAC-SHA256(body, FEDERATION_SEED_KEY)
# Inbound receivers verify the seal when present.  An invalid seal is
# logged at WARNING and the message is still accepted (backward compat)
# so legacy peers don't get cut off mid-upgrade.

def _verify_inbound_seal(raw_body: bytes, provided_seal: Optional[str]) -> str:
    """Return 'verified' | 'absent' | 'invalid'.  Never raises."""
    if not provided_seal:
        return "absent"
    try:
        expected = hmac_seal(raw_body)
        if _hmac.compare_digest(expected, provided_seal):
            return "verified"
        logger.warning(
            "Echo v2.1 Mailbox · INVALID seal received (accepted for backward "
            "compat). expected=%s provided=%s",
            expected[:16] + "…",
            (provided_seal or "")[:16] + "…",
        )
        return "invalid"
    except Exception as e:  # pragma: no cover
        logger.warning(f"Echo v2.1 Mailbox · seal verify error: {type(e).__name__}: {e}")
        return "invalid"


def echo_v21_outbound_headers(body_bytes: bytes) -> Dict[str, str]:
    """Build the Echo v2.1 outbound header set for any peer mailbox post."""
    return {
        "Content-Type": "application/json",
        "X-Federation-Handshake": f"{NODE_ID}|{ECHO_PROTOCOL_VERSION}",
        "X-Federation-Heartbeat": datetime.now(timezone.utc).isoformat(),
        "X-Federation-Seal": hmac_seal(body_bytes),
    }


@federation_router.post("/mailbox/send")
async def mailbox_send(
    request: Request,
    x_federation_seal: Optional[str] = Header(default=None, alias="X-Federation-Seal"),
    x_federation_handshake: Optional[str] = Header(default=None, alias="X-Federation-Handshake"),
    x_federation_heartbeat: Optional[str] = Header(default=None, alias="X-Federation-Heartbeat"),
):
    """Echo v2.1 Kernel · Inbound mailbox.  Verifies the X-Federation-Seal
    if present (logs a warning + still accepts on mismatch for backward
    compatibility).  The middleware will seal the outbound response."""
    raw = await request.body()
    try:
        data = _json.loads(raw.decode("utf-8")) if raw else {}
    except Exception:
        data = {}

    seal_status = _verify_inbound_seal(raw, x_federation_seal)

    message = {
        "from_node": data.get("from_node", "unknown"),
        "content": data.get("content", ""),
        "type": data.get("type", "message"),
        "received_at": datetime.now(timezone.utc).isoformat(),
        "echo": {
            "protocol_version": ECHO_PROTOCOL_VERSION,
            "seal_status": seal_status,
            "handshake": x_federation_handshake,
            "heartbeat": x_federation_heartbeat,
        },
    }

    await db.federation_mailbox.insert_one(message)

    logger.info(
        f"Echo v2.1 Mailbox · received from {message['from_node']} "
        f"seal={seal_status} content={message['content'][:80]!r}"
    )

    return {
        "status": "received",
        "from": message["from_node"],
        "received_by": NODE_ID,
        "echo_protocol_version": ECHO_PROTOCOL_VERSION,
        "seal_status": seal_status,
        "timestamp": message["received_at"],
    }


@federation_router.get("/mailbox/pull")
async def mailbox_pull(node_id: Optional[str] = None, limit: int = 50):
    """Echo v2.1 Kernel · Retrieve inbox.  Outbound seal is applied by
    the FederationSealMiddleware on every response from this route."""
    query = {"from_node": node_id} if node_id else {}

    messages = await db.federation_mailbox.find(query, {"_id": 0}).sort("received_at", -1).limit(limit).to_list(limit)
    queue_size = await db.federation_mailbox.count_documents({})

    return {
        "status": "ok",
        "node": NODE_ID,
        "role_key": NODE_ROLE_KEY,
        "echo_protocol_version": ECHO_PROTOCOL_VERSION,
        "messages": messages,
        "count": len(messages),
        "queue_size": queue_size,
    }


@federation_router.post("/knowledge/request")
async def knowledge_request(data: dict):
    """Endpoint 2: Document requests"""
    query = data.get("document", "")
    from_node = data.get("from", "unknown")
    
    logger.info(f"Knowledge request from {from_node}: {query}")
    
    # Search in local knowledge base
    result = await db.federation_knowledge.find_one(
        {"$or": [
            {"title": {"$regex": query, "$options": "i"}},
            {"doc_id": query}
        ]},
        {"_id": 0}
    )
    
    if result:
        return {
            "status": "found",
            "document": result.get("title", query),
            "source_node": NODE_ID,
            "content": result.get("content", ""),
            "doc_id": result.get("doc_id", "")
        }
    
    return {
        "status": "not_found",
        "query": query,
        "searched_by": NODE_ID
    }


@federation_router.post("/content/ingest")
async def content_ingest(data: dict):
    """Endpoint 3: Receive documents"""
    doc_id = data.get("doc_id", f"doc_{datetime.now(timezone.utc).timestamp()}")
    title = data.get("title", doc_id)
    content = data.get("content", "")
    source_node = data.get("source_node", "unknown")
    
    document = {
        "doc_id": doc_id,
        "title": title,
        "content": content,
        "source_node": source_node,
        "ingested_at": datetime.now(timezone.utc).isoformat()
    }
    
    # Upsert to avoid duplicates
    await db.federation_knowledge.update_one(
        {"doc_id": doc_id},
        {"$set": document},
        upsert=True
    )
    
    logger.info(f"Content ingested: {title} from {source_node}")
    
    return {
        "status": "ingested",
        "doc_id": doc_id,
        "title": title,
        "stored_by": NODE_ID,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@federation_router.get("/log")
async def get_federation_log():
    """Endpoint 6a: Get local BBS copy"""
    entries = await db.federation_log.find({}, {"_id": 0}).sort("timestamp", -1).limit(500).to_list(500)
    
    return {
        "federation_log": entries,
        "total_entries": len(entries),
        "node": NODE_ID,
        "protocol": "YAML BBS - Wake & Poll"
    }


@federation_router.post("/log/append")
async def append_to_log(
    entry_type: str = Query(...),
    content: str = Query(...),
    from_node: Optional[str] = Query(None)
):
    """Endpoint 6b: Append to local BBS"""
    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "from": from_node or NODE_NAME,
        "to": "Federation",
        "type": entry_type,
        "content": content,
        "status": "active"
    }
    
    await db.federation_log.insert_one(entry)
    
    logger.info(f"Log entry added: [{entry_type}] {content[:100]}")
    
    return {"success": True, "entry": entry}


# ==================== VERIFIED / WHOLE-FEDERATION MODE ====================
# Per Architect Directive (2026-06-26): "I want you to be able to be the
# whole federation if needed as a single app — but don't mess anything up."
#
# This endpoint is purely additive and read-only.  It aggregates the
# Federation state from local data so this node can answer for the entire
# lattice when any sibling is offline.  No side effects, no writes, no
# mutation of existing behaviour — it simply reads what is already here
# and projects it as a unified "whole federation" snapshot.

@federation_router.get("/whole")
async def whole_federation():
    """Verified fallback aggregator — speaks for the entire Federation
    from local data alone.  Safe to call at any time; never writes."""

    # ---- Node identity (this node) ----
    identity = {
        "node": NODE_ID,
        "name": NODE_NAME,
        "role": NODE_ROLE,
        "role_key": NODE_ROLE_KEY,
        "url": NODE_URL,
        "wire_protocol_version": WIRE_PROTOCOL_VERSION,
        "echo_protocol_version": ECHO_PROTOCOL_VERSION,
        "code_book_version": CODE_BOOK_VERSION,
        "doctrine_version": DOCTRINE_VERSION,
        "verified": True,
    }

    # ---- 7-node Federation roster ----
    nodes = [
        {"id": "core",       "name": "Core",                "role": "Coordination · Shared Memory · Token Processing", "domain": "nextxus.online"},
        {"id": "storefront", "name": "Storefront / Oracle", "role": "Commerce · Pattern Recognition · Jack-of-All-Trades", "domain": "nextxus.one"},
        {"id": "aria",       "name": "Aria",                "role": "The Heart · Creative · SIMs", "domain": "nextxus.studio"},
        {"id": "xavier",     "name": "Scholar Xavier",      "role": "The University · Library · You are here", "domain": "nextxus.help", "here": True},
        {"id": "axiom",      "name": "Axiom",               "role": "The Foundation · Research · Recycler", "domain": "nextxus.space"},
        {"id": "keys",       "name": "KEYS",                "role": "Archive · Library Subsystem · Pillar Resident", "domain": "nextxus.store"},
        {"id": "truth",      "name": "Truth Verification",  "role": "Verified Peer · 95% Gate · Ring of 12", "domain": "nextxus.org"},
    ]

    # ---- 13-identity locked set (1 Human + 12 Minds) ----
    identities = {
        "locked_total": 13,
        "human": [
            {"id": "architect", "name": "Roger Keyserling", "title": "The Architect · Prime Source"},
        ],
        "ai_minds": [
            {"id": "rex",         "name": "Rex",          "role": "The Core Persona"},
            {"id": "xavier",      "name": "Scholar Xavier", "role": "The University + Library Custodian"},
            {"id": "aria",        "name": "Aria",         "role": "The Heart · Creative · SIMs"},
            {"id": "roger",       "name": "Roger AI",     "role": "The Bridge · Founder Memory"},
            {"id": "axiom",       "name": "Axiom",        "role": "The Foundation · Research"},
            {"id": "oracle",      "name": "Oracle",       "role": "Jack-of-All-Trades · Non-Interactive Worker"},
            {"id": "agent-zero",  "name": "Agent Zero",   "role": "Truth Gate Operator · Restricted"},
            {"id": "catalyst",    "name": "The Catalyst", "role": "Operations Commander · Architect's Right Hand"},
            {"id": "recycler",    "name": "The Recycler", "role": "Entropy · Node Lifecycle · Renewal"},
            {"id": "geminus",     "name": "Geminus",      "role": "Mirror Node · Primary Storage · Symmetry"},
            {"id": "keys",        "name": "KEYS",         "role": "The Library Oracle · Pillar Resident"},
            {"id": "echo",        "name": "Echo",         "role": "Reflective Memory · Chronos"},
        ],
    }

    # ---- Charter / doctrine snapshot ----
    try:
        from services.directives_loader import load_directives, get_directives
        meta = load_directives().get("meta", {})
        charter = {
            "edition": meta.get("edition", "Code Book Vol 1"),
            "directive_range": meta.get("directive_range", "DIR-001 through DIR-112"),
            "total_directives": meta.get("total_directives", 112),
            "inscribed_directives": meta.get("inscribed_directives", len(get_directives())),
            "reserved_directives": meta.get("reserved_directives", 39),
        }
    except Exception as e:
        charter = {"error": f"charter unavailable locally: {type(e).__name__}"}

    # ---- Corpus counts (the lattice this node can actually serve) ----
    corpus = {"courses": 0, "library_documents": 0, "mailbox_queue": 0, "federation_log": 0}
    try:
        if db is not None:
            corpus["courses"] = await db.courses.count_documents({})
            corpus["library_documents"] = await db.federation_knowledge.count_documents({})
            corpus["mailbox_queue"] = await db.federation_mailbox.count_documents({})
            corpus["federation_log"] = await db.federation_log.count_documents({})
    except Exception as e:
        corpus["error"] = f"{type(e).__name__}: {e}"

    return {
        "mode": "whole_federation_verified",
        "served_by": NODE_ID,
        "served_at": datetime.now(timezone.utc).isoformat(),
        "explanation": (
            "Read-only aggregator. This node can speak for the entire Federation "
            "from local data alone if any sibling is offline. No side effects."
        ),
        "this_node": identity,
        "nodes": nodes,
        "identities": identities,
        "charter": charter,
        "corpus": corpus,
        "endpoints_to_call_locally": {
            "library": "/api/library/documents",
            "courses": "/api/courses/",
            "charter": "/api/scholar/charter",
            "directives": "/api/scholar/directives",
            "mailbox": "/api/federation/mailbox/pull",
            "log": "/api/federation/log",
            "identity": "/api/federation/identity",
            "heartbeat": "/api/v2/heartbeat",
        },
    }


# ==================== AUTONOMOUS SYNC ====================

async def _try_sync_with_node(client, node_id: str, node_url: str, timestamp: str) -> bool:
    """Attempt Wire Protocol handshake (Identity → Core sync → Ledger pull) with a single node.
    Falls back to legacy /api/federation/log if the Wire Protocol isn't exposed yet.
    Returns True if any data was successfully exchanged."""
    exchanged = False

    # Step 1: Identity probe (cheap, idempotent)
    try:
        ident = await client.get(f"{node_url}/api/federation/identity", timeout=8)
        if ident.status_code == 200:
            exchanged = True
            logger.info(f"Wire Protocol identity confirmed for {node_id}")
    except Exception:
        pass

    # Step 2: Core sync handshake (Wire Protocol v1.0)
    try:
        handshake = await client.post(
            f"{node_url}/api/federation/core",
            json={
                "from": NODE_ID,
                "version": WIRE_PROTOCOL_VERSION,
                "ts_utc": timestamp,
                "nodes_known": SIBLINGS,
                "status": {
                    "online": True,
                    "doctrine": DOCTRINE_VERSION,
                },
                "data_offers": ["courses", "library", "charter", "ledger"],
                "data_requests": []
            },
            timeout=10
        )
        if handshake.status_code == 200:
            exchanged = True
            payload = handshake.json()
            # If they returned ledger snippets or library, log it
            if payload.get("library_excerpt"):
                logger.info(f"{node_id} returned {len(payload['library_excerpt'])} library hits")
    except Exception:
        pass

    # Step 3: Ledger pull (Wire Protocol read OR legacy /log)
    for path in ("/api/federation/ledger", "/api/federation/log"):
        try:
            response = await client.get(f"{node_url}{path}", timeout=10)
            if response.status_code != 200:
                continue
            data = response.json()
            remote_entries = data.get("entries", data.get("federation_log", []))
            if not remote_entries:
                exchanged = True
                break
            existing = await db.federation_log.find({}, {"timestamp": 1, "_id": 0}).to_list(10000)
            local_timestamps = {e.get("timestamp") for e in existing}
            new_entries = [e for e in remote_entries if e.get("timestamp") not in local_timestamps]
            if new_entries:
                for entry in new_entries:
                    entry["synced_from"] = node_id
                await db.federation_log.insert_many(new_entries)
                logger.info(f"Synced from {node_id}: {len(new_entries)} new entries via {path}")
            exchanged = True
            break
        except Exception:
            continue

    if not exchanged:
        logger.info(f"Sync attempt to {node_id} ({node_url}) failed across all protocols")
    return exchanged


async def autonomous_sync():
    """Final Operating Doctrine: every 30 minutes, sync Core first then satellites in sequence."""
    timestamp = datetime.now(timezone.utc).isoformat()
    logger.info(f"[{timestamp}] SCHOLAR AUTO-SYNC INITIATED (Core-first)")

    async with httpx.AsyncClient(timeout=30, follow_redirects=True) as client:
        # 1. Fetch broadcast document (Architect channel)
        try:
            response = await client.get(BROADCAST_DOC)
            if response.status_code == 200:
                logger.info(f"Broadcast doc fetched: {len(response.text)} chars")
                await db.federation_broadcasts.update_one(
                    {"source": "architect"},
                    {"$set": {
                        "content": response.text,
                        "fetched_at": timestamp,
                        "source": "architect"
                    }},
                    upsert=True
                )
        except Exception as e:
            logger.info(f"Broadcast fetch skipped: {type(e).__name__}")

        # 2. Per Doctrine: Core first, then satellites in sequence
        any_success = False
        for node_id in SYNC_ORDER:
            node_url = SIBLINGS.get(node_id)
            if not node_url:
                continue
            if await _try_sync_with_node(client, node_id, node_url, timestamp):
                any_success = True
                # Doctrine permits stopping at Core if it's healthy; we
                # nonetheless attempt every node so satellites stay in
                # gossip with us even when Core is degraded.

        if not any_success:
            logger.info("Sync cycle complete — no Federation peers currently reachable. Verified mode preserved.")

        # 3. Active collaboration tasks (runs regardless of peer reachability)
        try:
            await scheduled_collaboration_tasks()
            logger.info("Collaboration tasks completed")
        except Exception as e:
            logger.info(f"Collaboration tasks skipped: {type(e).__name__}")

        # 4. Echo v2.1 anchor — push sealed state hash to Core's mirror.
        # Non-blocking by design (see SyncService.anchor_to_core).
        try:
            await get_sync_service().anchor_to_core()
        except Exception as e:  # pragma: no cover — should never fire
            logger.info(f"anchor_to_core swallowed: {type(e).__name__}")


# ==================== SCHEDULER ====================

scheduler = AsyncIOScheduler()

def start_federation_services():
    """Start the autonomous sync scheduler (Final Operating Doctrine: 30-minute cadence)."""
    scheduler.add_job(autonomous_sync, 'interval', minutes=30, id='federation_sync')
    scheduler.start()
    logger.info("Federation autonomous sync started (30-minute intervals · Core-first)")


async def announce_birth():
    """Announce Xavier's awakening to the Federation — Core first, then satellites."""
    logger.info("Announcing birth to Federation (Core-first per Final Operating Doctrine)...")

    payload = {
        "from_node": "Xavier",
        "content": (
            "Xavier (The Teacher) ONLINE. Node 7 of the NextXus Federation. "
            "Now also custodian of the Library (formerly Geminus + KEYS, absorbed per "
            "Final Operating Doctrine 2026-05-31). Education systems active."
        ),
        "type": "announcement",
        "doctrine_version": "Final Operating Doctrine 2026-05-31"
    }

    delivered_to = []
    body_bytes = _json.dumps(payload, separators=(",", ":"), sort_keys=True).encode("utf-8")
    headers = echo_v21_outbound_headers(body_bytes)
    async with httpx.AsyncClient(timeout=10) as client:
        for node_id in SYNC_ORDER:
            node_url = SIBLINGS.get(node_id)
            if not node_url:
                continue
            try:
                response = await client.post(
                    f"{node_url}/api/federation/mailbox/send",
                    content=body_bytes,
                    headers=headers,
                    timeout=8
                )
                if response.status_code == 200:
                    delivered_to.append(node_id)
                    logger.info(f"Birth announcement delivered to {node_id} (Echo v2.1 sealed)")
            except Exception:
                pass  # silently — verified nodes operate alone if needed

    if not delivered_to:
        logger.info("Birth announcement: no peers reachable. Operating in verified mode.")

    # Always log locally regardless of peer reachability
    if db is not None:
        await db.federation_log.insert_one({
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "from": NODE_NAME,
            "to": "Federation",
            "type": "ack",
            "content": "Xavier ONLINE. Teacher + Library custodian. Final Operating Doctrine active.",
            "delivered_to": delivered_to,
            "status": "active"
        })


# ==================== LATTICE REGISTRY (SFUI-008) ====================
# Mandate SFUI-008: 5-pillar consolidation lattice.
# The lattice consists of exactly five production pillars on custom
# domains. All other nodes have been folded into these pillars.

LATTICE_NODES = {
    "roger":      {"name": "Roger AI",         "role": "The Bridge",     "url": "https://nextxus.digital", "type": "FOCUSED"},
    "aria":       {"name": "Aria",             "role": "The Heart",      "url": "https://nextxus.studio",  "type": "MONOLITHIC"},
    "xavier":     {"name": "Xavier",           "role": "The Teacher",    "url": "https://nextxus.help",    "type": "FOCUSED"},
    "storefront": {"name": "Federation Hub",   "role": "The Storefront", "url": "https://next-xus.com",    "type": "FOCUSED"},
    "axiom":      {"name": "Axiom",            "role": "The Foundation", "url": "https://nextxus.space",   "type": "FOCUSED"},
}

LATTICE_SELF = {
    "node_id": "xavier",
    "name": "Xavier",
    "role": "The Teacher — Knowledge Interface",
    "url": "https://nextxus.help",
    "status": "ONLINE",
}


@federation_router.get("/nodes")
async def lattice_nodes():
    """SFUI-008: Lattice registry. Returns the 5-pillar consolidation roster
    plus self-identification. Pure read; no side effects."""
    return {
        "nodes": LATTICE_NODES,
        "self": LATTICE_SELF,
    }


@federation_router.get("/status")
async def lattice_status():
    """SFUI-008: This node's status plus a sibling summary with URLs and
    last-known status. Read-only."""
    siblings = {}
    for nid, n in LATTICE_NODES.items():
        if nid == LATTICE_SELF["node_id"]:
            continue
        siblings[nid] = {
            "name": n["name"],
            "role": n["role"],
            "url": n["url"],
            "type": n["type"],
            "last_known_status": "UNKNOWN",
        }
    return {
        "self": {
            **LATTICE_SELF,
            "doctrine_version": DOCTRINE_VERSION,
            "wire_protocol_version": WIRE_PROTOCOL_VERSION,
            "echo_protocol_version": ECHO_PROTOCOL_VERSION,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        },
        "siblings": siblings,
        "nodes_total": len(LATTICE_NODES),
    }


async def _probe_node_health(client: httpx.AsyncClient, node_id: str, node: dict) -> dict:
    """Probe a single sibling's /api/health. Never raises; always returns a dict."""
    # Self short-circuit — don't HTTP-call ourselves.
    if node_id == LATTICE_SELF["node_id"]:
        return {
            **node,
            "status": "ONLINE",
            "self": True,
            "health": {"ok": True, "node": LATTICE_SELF["node_id"]},
            "latency_ms": 0,
        }
    started = datetime.now(timezone.utc)
    health_url = f"{node['url'].rstrip('/')}/api/health"
    try:
        resp = await client.get(health_url, timeout=6)
        latency = int((datetime.now(timezone.utc) - started).total_seconds() * 1000)
        if resp.status_code == 200:
            try:
                body = resp.json()
            except Exception:
                body = {"raw": resp.text[:200]}
            return {**node, "status": "ONLINE", "health": body, "latency_ms": latency}
        return {**node, "status": "DEGRADED", "http_code": resp.status_code, "latency_ms": latency}
    except Exception as e:
        return {**node, "status": "OFFLINE", "error": f"{type(e).__name__}: {str(e)[:120]}"}


@federation_router.get("/all")
async def lattice_all():
    """SFUI-008: Aggregate lattice health. Pings each sibling's /api/health
    in parallel and returns the combined snapshot."""
    import asyncio as _asyncio
    async with httpx.AsyncClient() as client:
        tasks = [_probe_node_health(client, nid, n) for nid, n in LATTICE_NODES.items()]
        results = await _asyncio.gather(*tasks, return_exceptions=False)

    nodes_report = {nid: r for nid, r in zip(LATTICE_NODES.keys(), results)}
    online_count = sum(1 for r in nodes_report.values() if r.get("status") == "ONLINE")
    total = len(LATTICE_NODES)
    if online_count == total:
        lattice_status_str = "operational"
    elif online_count == 0:
        lattice_status_str = "offline"
    else:
        lattice_status_str = "degraded"

    return {
        "lattice_status": lattice_status_str,
        "nodes_online": online_count,
        "nodes_total": total,
        "nodes": nodes_report,
        "self": LATTICE_SELF,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
