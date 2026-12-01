"""
Exchange routes — Tri-Modal Commerce (Architect directive 2026-06)
Modes: 1) Courses (existing) · 2) Books/Library (existing) · 3) The Exchange —
token-priced offerings: AI Tutoring sessions, Digital Artifacts, Memberships.

Spends tokens from the same bearer-instrument codes minted by Gumroad
(`redemption_codes` collection — see redeem_routes.py). 1 token = $5.

Endpoints:
  GET  /api/exchange/offerings            — catalog of third-mode offerings
  POST /api/exchange/spend                — spend tokens from a bearer code
  GET  /api/exchange/artifact/{id}?code=  — gated artifact download
"""

from __future__ import annotations

import logging
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import FileResponse
from pydantic import BaseModel, ConfigDict, Field

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/exchange", tags=["exchange"])

_db = None


def init_exchange_routes_db(database):
    global _db
    _db = database


ARTIFACTS_DIR = Path(__file__).resolve().parent.parent / "data" / "artifacts"

MEMBERSHIP_DURATION_DAYS = 90

OFFERINGS = {
    "tutoring-deep-dive": {
        "id": "tutoring-deep-dive",
        "mode": "tutoring",
        "title": "Deep-Dive Tutoring Session with Xavier",
        "tokens": 1,
        "description": (
            "One dedicated deep-dive session with Scholar Xavier's tutor engine on any "
            "course or topic — plus a scheduling channel to the Architect for a live follow-up. "
            "Your session pass is recorded against your bearer code."
        ),
    },
    "artifact-prompt-codex-vol1": {
        "id": "artifact-prompt-codex-vol1",
        "mode": "artifact",
        "title": "Federation Prompt Codex · Vol 1",
        "tokens": 1,
        "description": (
            "A downloadable working codex of 25 battle-tested prompt patterns authored by "
            "Scholar Xavier — reasoning scaffolds, truth-gate framings, Socratic drills, and "
            "study-acceleration templates."
        ),
        "file": "prompt_codex_vol1.md",
        "filename": "NextXus_Federation_Prompt_Codex_Vol1.md",
    },
    "artifact-ethical-ai-audit": {
        "id": "artifact-ethical-ai-audit",
        "mode": "artifact",
        "title": "Ethical AI Audit Checklist",
        "tokens": 1,
        "description": (
            "The Federation's practical audit instrument: a 7-gate checklist for evaluating "
            "any AI system against the Truth Gate, transparency, consent, and long-game "
            "directives. Companion to the Ethical AI Development Track."
        ),
        "file": "ethical_ai_audit_checklist.md",
        "filename": "NextXus_Ethical_AI_Audit_Checklist.md",
    },
    "membership-scholar-circle": {
        "id": "membership-scholar-circle",
        "mode": "membership",
        "title": "Scholar Circle Membership · 90 Days",
        "tokens": 6,
        "description": (
            "Ninety days inside the Scholar Circle: priority tutoring access, every current "
            "and future digital artifact included, and standing invitation to Federation "
            "study sessions. Recorded on-chain-of-record against your bearer code."
        ),
        "duration_days": MEMBERSHIP_DURATION_DAYS,
    },
}


class SpendRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")
    code: str = Field(min_length=4, max_length=64)
    offering_id: str = Field(min_length=1, max_length=128)
    email: Optional[str] = Field(default=None, max_length=320)


def _normalize(code: str) -> str:
    return (code or "").strip().upper().replace(" ", "")


def _fulfillment(offering: dict, code: str, purchase: dict) -> dict:
    mode = offering["mode"]
    payload = {
        "offering_id": offering["id"],
        "mode": mode,
        "title": offering["title"],
        "tokens_spent": purchase.get("tokens_spent", offering["tokens"]),
        "granted_at": purchase.get("granted_at"),
    }
    if mode == "artifact":
        payload["download_url"] = f"/api/exchange/artifact/{offering['id']}?code={code}"
        payload["message"] = "Artifact unlocked. Your download link is permanent for this code."
    elif mode == "membership":
        payload["expires_at"] = purchase.get("expires_at")
        payload["message"] = (
            f"Welcome to the Scholar Circle. Membership active until {purchase.get('expires_at', '')[:10]}. "
            "All digital artifacts are now included — unlock them with this same code at no extra tokens."
        )
    elif mode == "tutoring":
        payload["session_pass"] = f"{code}-DD{purchase.get('sequence', 1)}"
        payload["message"] = (
            "Deep-Dive session pass active. Open any course tutor or the Xavier chat and begin — "
            "quote your pass ID. To schedule a live follow-up with the Architect, email keyhole@nextxus.net "
            "with your pass ID in the subject line."
        )
    return payload


@router.get("/offerings")
async def list_offerings():
    return {
        "modes": [
            {"mode": "courses", "title": "University Courses", "route": "/#catalog"},
            {"mode": "library", "title": "Books & Library", "route": "/library"},
            {"mode": "exchange", "title": "The Exchange", "route": "/exchange"},
        ],
        "token_value_usd": 5,
        "offerings": [
            {k: v for k, v in o.items() if k != "file"}
            for o in OFFERINGS.values()
        ],
    }


@router.post("/spend")
async def spend_tokens(payload: SpendRequest):
    """
    Spend tokens from a bearer code on a third-mode offering.
      200 — granted (idempotent: re-spending same offering returns prior grant)
      402 — insufficient tokens
      404 — unknown code or offering
    """
    if _db is None:
        raise HTTPException(500, "Database not ready")

    code = _normalize(payload.code)
    if not code:
        raise HTTPException(400, "Code is required")

    offering = OFFERINGS.get(payload.offering_id)
    if not offering:
        raise HTTPException(404, "Unknown offering.")

    doc = await _db.redemption_codes.find_one({"code": code}, {"_id": 0})
    if not doc:
        raise HTTPException(404, "That code isn't recognized. Check for typos.")

    # Idempotency — already purchased this offering with this code
    prior = await _db.exchange_purchases.find_one(
        {"code": code, "offering_id": offering["id"]}, {"_id": 0}
    )
    if prior:
        result = _fulfillment(offering, code, prior)
        result["already_purchased"] = True
        result["tokens_remaining"] = int(doc.get("tokens_remaining", 0))
        return result

    # Membership perk — artifacts are free for active Scholar Circle members
    cost = offering["tokens"]
    if offering["mode"] == "artifact":
        membership = await _db.exchange_purchases.find_one(
            {"code": code, "mode": "membership"}, {"_id": 0}
        )
        if membership and membership.get("expires_at", "") > datetime.now(timezone.utc).isoformat():
            cost = 0

    if "token_value" not in doc:
        raise HTTPException(
            402,
            "This is a legacy course-ticket code — it can only unlock courses. "
            "Bearer token codes work here.",
        )

    tokens_remaining = int(doc.get("tokens_remaining", 0))
    if tokens_remaining < cost:
        raise HTTPException(
            402,
            f"This code has {tokens_remaining} tokens — you need {cost} for this offering.",
        )

    now = datetime.now(timezone.utc)
    now_iso = now.isoformat()
    new_remaining = tokens_remaining - cost

    purchase = {
        "code": code,
        "offering_id": offering["id"],
        "mode": offering["mode"],
        "title": offering["title"],
        "tokens_spent": cost,
        "email": (payload.email or "").strip().lower() or None,
        "granted_at": now_iso,
    }
    if offering["mode"] == "membership":
        purchase["expires_at"] = (now + timedelta(days=offering["duration_days"])).isoformat()
    if offering["mode"] == "tutoring":
        prior_sessions = await _db.exchange_purchases.count_documents(
            {"code": code, "mode": "tutoring"}
        )
        purchase["sequence"] = prior_sessions + 1

    await _db.exchange_purchases.insert_one(dict(purchase))
    if cost > 0:
        await _db.redemption_codes.update_one(
            {"code": code},
            {"$set": {
                "tokens_remaining": new_remaining,
                "status": "spent" if new_remaining == 0 else "partial",
                "last_redeemed_at": now_iso,
            }},
        )

    logger.info(
        "Exchange spend code=%s offering=%s cost=%d remaining=%d",
        code, offering["id"], cost, new_remaining,
    )
    result = _fulfillment(offering, code, purchase)
    result["tokens_remaining"] = new_remaining
    if cost == 0:
        result["message"] = "Included with your Scholar Circle membership — no tokens spent. " + result.get("message", "")
    return result


@router.get("/artifact/{offering_id}")
async def download_artifact(offering_id: str, code: str = Query(...)):
    if _db is None:
        raise HTTPException(500, "Database not ready")

    offering = OFFERINGS.get(offering_id)
    if not offering or offering["mode"] != "artifact":
        raise HTTPException(404, "Unknown artifact.")

    normalized = _normalize(code)
    purchase = await _db.exchange_purchases.find_one(
        {"code": normalized, "offering_id": offering_id}, {"_id": 0}
    )
    if not purchase:
        raise HTTPException(403, "This code hasn't unlocked this artifact yet.")

    path = ARTIFACTS_DIR / offering["file"]
    if not path.exists():
        raise HTTPException(500, "Artifact file missing — contact the Architect.")

    return FileResponse(
        path,
        media_type="text/markdown",
        filename=offering["filename"],
    )
