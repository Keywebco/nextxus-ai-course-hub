"""
Library Wing — Document Portal & Archives
==========================================
Per Architect directive (2026-06-09): Xavier's app is now a Unified Knowledge
Gateway with two wings:

  • University — curriculum & courses (existing)
  • Library    — browsable document collection (this module)

The Library is the natural home of the corpus Xavier inherited when Geminus
and KEYS were absorbed (Final Operating Doctrine 2026-05-31). Documents live
in `federation_knowledge` (MongoDB). Donations arrive via the Wire Protocol
/gift endpoint and surface here automatically.
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from fastapi import APIRouter, Query, HTTPException
from datetime import datetime, timezone
from typing import Optional
import logging
import re

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/library", tags=["Library Wing"])

# Database injected by server.py
db = None


def init_library_routes_db(database):
    global db
    db = database


def _summarize(content: str, max_chars: int = 240) -> str:
    """Return a clean first-paragraph summary suitable for catalog cards."""
    if not content:
        return ""
    cleaned = re.sub(r"\s+", " ", content).strip()
    if len(cleaned) <= max_chars:
        return cleaned
    cut = cleaned[:max_chars].rsplit(" ", 1)[0]
    return f"{cut}…"


def _shape_card(doc: dict) -> dict:
    """Compact card shape for the browse grid."""
    content = doc.get("content", "") or ""
    return {
        "doc_id": doc.get("doc_id"),
        "title": doc.get("title") or doc.get("doc_id"),
        "summary": _summarize(content),
        "char_count": len(content),
        "source_node": doc.get("source_node", "scholar"),
        "topic": doc.get("topic"),
        "gift_type": doc.get("gift_type"),
        "ingested_at": doc.get("ingested_at") or doc.get("received_at") or doc.get("retrieved_at"),
        "has_content": bool(content),
        "has_audio": bool(doc.get("audio_url")),
        "audio_pending": bool(doc.get("audio_pending")),
    }


@router.get("/")
async def library_root():
    """Library landing payload — counts + featured collections."""
    if db is None:
        raise HTTPException(status_code=503, detail="Database not initialized")
    total = await db.federation_knowledge.count_documents({})
    with_content = await db.federation_knowledge.count_documents({"content": {"$ne": ""}})
    # Top source nodes for the "Donors" rail
    pipeline = [
        {"$group": {"_id": "$source_node", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}},
        {"$limit": 6},
    ]
    donors_raw = await db.federation_knowledge.aggregate(pipeline).to_list(6)
    donors = [{"source_node": d["_id"] or "unknown", "count": d["count"]} for d in donors_raw]

    return {
        "wing": "library",
        "host_node": "scholar",
        "title": "The Library",
        "tagline": "Open archive of NextXus Federation knowledge",
        "totals": {
            "documents": total,
            "with_content": with_content,
        },
        "donors": donors,
        "absorbed_collections": ["geminus", "keys"],
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@router.get("/documents")
async def list_documents(
    q: Optional[str] = Query(default=None, description="Search title + content"),
    source: Optional[str] = Query(default=None, description="Filter by source_node"),
    has_content: bool = Query(default=True, description="Hide empty seed records"),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=24, ge=1, le=100),
):
    """Browse the Library document collection."""
    if db is None:
        raise HTTPException(status_code=503, detail="Database not initialized")

    query: dict = {}
    if q:
        query["$or"] = [
            {"title": {"$regex": re.escape(q), "$options": "i"}},
            {"content": {"$regex": re.escape(q), "$options": "i"}},
        ]
    if source:
        query["source_node"] = source
    if has_content:
        query["content"] = {"$ne": ""}

    total = await db.federation_knowledge.count_documents(query)
    cursor = db.federation_knowledge.find(query, {"_id": 0}).skip(skip).limit(limit)
    docs = [_shape_card(d) for d in await cursor.to_list(limit)]
    # Sort by ingested_at desc, falling back to doc_id
    docs.sort(key=lambda d: d.get("ingested_at") or "", reverse=True)

    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "count": len(docs),
        "documents": docs,
    }


@router.get("/documents/{doc_id}")
async def get_document(doc_id: str):
    """Retrieve a single Library document by id."""
    if db is None:
        raise HTTPException(status_code=503, detail="Database not initialized")
    doc = await db.federation_knowledge.find_one({"doc_id": doc_id}, {"_id": 0})
    if not doc:
        raise HTTPException(status_code=404, detail=f"Document '{doc_id}' not found in Library")
    return {
        "doc_id": doc.get("doc_id"),
        "title": doc.get("title") or doc.get("doc_id"),
        "content": doc.get("content", ""),
        "char_count": len(doc.get("content", "") or ""),
        "source_node": doc.get("source_node", "scholar"),
        "topic": doc.get("topic"),
        "gift_type": doc.get("gift_type"),
        "metadata": doc.get("metadata", {}),
        "ingested_at": doc.get("ingested_at") or doc.get("received_at") or doc.get("retrieved_at"),
        "audio_url": doc.get("audio_url"),
        "audio_title": doc.get("audio_title"),
        "audio_mime": doc.get("audio_mime"),
        "audio_pending": bool(doc.get("audio_pending")),
        "book_vol": doc.get("book_vol"),
    }
