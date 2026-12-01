"""
Federation Satellite — Public catalog endpoint
----------------------------------------------
Per the Federation Integration Directive (2026-05-13), Xavier is a
"Satellite Resident" of the truth-gate-core at nextxus.info. The core's
footer buttons will sell Xavier's courses on Xavier's behalf — so the
core needs a clean, public, read-only view of what's sellable.

This endpoint is intentionally minimal: just what an external buyer-flow
needs, no Pydantic models bloated with internal fields. Per [DIR-053]
Technology-Agnostic Design, the shape is plain JSON, no SDK required.

Endpoints:
  GET /api/satellite/identity       — who Xavier is to the Federation
  GET /api/satellite/catalog        — sellable items (consultation + courses)
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from __future__ import annotations

import os
from typing import Optional

from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/satellite", tags=["federation-satellite"])

_db = None


def init_satellite_db(database):
    global _db
    _db = database


@router.get("/identity")
async def satellite_identity():
    """Xavier's identity card for the Federation core ledger."""
    return {
        "node_id": "scholar",
        "node_number": 7,
        "node_name": "Xavier",
        "node_role": "The Teacher",
        "node_domain": "https://nextxus.help",
        "satellite_status": "active",
        "core_ledger": "https://nextxus.info",
        "charter_url": "/api/scholar/charter",
        "charter_yaml_url": "/api/scholar/directives.yaml",
        "catalog_url": "/api/satellite/catalog",
        "edition": "Cathedral Edition v1.1",
        "binding_anchors": [
            "DIR-000 Truth Gate",
            "DIR-071 Hollow Vessel Protocol",
            "DIR-072 Ring of Perspectives",
            "DIR-073 Spark and Lens Covenant",
        ],
    }


@router.get("/catalog")
async def satellite_catalog():
    """
    Sellable items — consultation (Gumroad) + every paid course that has
    a Gumroad URL wired. Free courses are included with `purchase_url=None`
    so the core can choose to display them as "learn now, free" cards.

    Per [DIR-000] Truth Gate: only items with a real purchase route are
    marked `sellable: true`. Items without a wired URL are honestly
    flagged `sellable: false, reason: "checkout_not_configured"`.
    """
    if _db is None:
        raise HTTPException(500, "Database not ready")

    consultation_url = (os.environ.get("GUMROAD_CONSULTATION_URL", "") or "").strip()

    items = [
        {
            "item_type": "consultation",
            "id": "consultation_3usd",
            "title": "30-min Xavier Consultation",
            "description": "30 minutes 1:1 with Roger Keyserling, Architect of the NextXus Federation.",
            "price_usd": 3.00,
            "purchase_url": consultation_url or None,
            "sellable": bool(consultation_url),
            "reason": None if consultation_url else "checkout_not_configured",
            "source_node": "scholar",
            "deep_link": "https://nextxus.help",
        }
    ]

    cursor = _db.courses.find(
        {},
        {
            "_id": 0,
            "course_id": 1,
            "title": 1,
            "subject": 1,
            "level": 1,
            "duration": 1,
            "price": 1,
            "instructor": 1,
            "description": 1,
            "gumroad_url": 1,
        },
    )
    async for c in cursor:
        price = float(c.get("price") or 0)
        gumroad_url: Optional[str] = c.get("gumroad_url")
        if price == 0:
            sellable = False
            reason = "free"
        elif gumroad_url:
            sellable = True
            reason = None
        else:
            sellable = False
            reason = "checkout_not_configured"

        items.append({
            "item_type": "course",
            "id": c.get("course_id"),
            "title": c.get("title"),
            "subject": c.get("subject"),
            "level": c.get("level"),
            "duration": c.get("duration"),
            "instructor": c.get("instructor"),
            "description": (c.get("description") or "")[:280],
            "price_usd": price,
            "purchase_url": gumroad_url if (sellable and gumroad_url) else None,
            "sellable": sellable,
            "reason": reason,
            "source_node": "scholar",
            "deep_link": f"https://nextxus.help/course/{c.get('course_id')}",
        })

    sellable_count = sum(1 for x in items if x["sellable"])
    return {
        "source_node": "scholar",
        "total_items": len(items),
        "sellable_count": sellable_count,
        "items": items,
    }
