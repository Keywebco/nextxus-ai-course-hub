"""
Redeem Code routes — Bearer-Instrument Token Model (DIR-073)
-------------------------------------------------------------
Architect directive (2026-05-27 Final): codes are no longer course
tickets — they are SIGNED BEARER INSTRUMENTS. Gumroad acts as the
issuing authority (the "central bank"). Each code carries a face
value in tokens (1 token = $5 USD), and the student chooses at
redemption time which course(s) to spend them on.

Logical model:
  • Gumroad sells $X worth of tokens → mints a code with
    `token_value = $X / 5` and `tokens_remaining = token_value`
  • Student pastes the code on any course page → backend reads the
    course's price in tokens (`ceil(course.price / 5)`), checks the
    code has enough remaining tokens, deducts, grants enrollment.
  • If `tokens_remaining > 0` after deduction, the code stays
    spendable — student can spend the residual on a different
    course later.
  • If `tokens_remaining == 0`, code becomes inert ("fully spent").

Storage (`redemption_codes` collection):
    { code, token_value, tokens_remaining, status, created_at,
      source, redemptions: [{course_id, course_tokens, granted_at, email}] }
  - `course_id` field on the doc is now optional/legacy ("*" or omitted)
  - `redemptions` is an append-only list of spend events

Endpoints:
  POST /api/redeem/code   — student spends from a code on a chosen course
  POST /api/redeem/issue  — admin/architect mints new codes (secret-gated)
  GET  /api/redeem/stats  — aggregate stats
"""

from __future__ import annotations

import logging
import math
import os
import secrets
import string
from datetime import datetime, timezone
from typing import Optional

from fastapi import APIRouter, HTTPException, Header
from pydantic import BaseModel, ConfigDict, Field

from services.email_service import send_redemption_confirmation_email

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/redeem", tags=["redeem"])

TOKEN_VALUE_USD = 5  # 1 Federation Token = $5

_db = None


def init_redeem_routes_db(database):
    global _db
    _db = database


# =====================================================================
# Models
# =====================================================================

class RedeemRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")
    code: str = Field(min_length=4, max_length=64)
    course_id: str = Field(min_length=1, max_length=128)
    email: Optional[str] = Field(default=None, max_length=320)


class IssueRequest(BaseModel):
    model_config = ConfigDict(extra="ignore")
    count: int = Field(default=1, ge=1, le=500)
    # Face value of each minted code, in tokens. Default 1 token = $5.
    # When Gumroad sells $250, mint with token_value=50.
    token_value: int = Field(default=1, ge=1, le=10000)
    source: str = Field(default="architect", max_length=64)
    # Architect may supply explicit code strings (e.g. daily date-codes
    # like "5-27-fat") instead of random SCHX-format. If non-empty,
    # `count` is ignored and each entry becomes its own code at the
    # same `token_value`.
    custom_codes: Optional[list[str]] = Field(default=None)


# =====================================================================
# Helpers
# =====================================================================

_ALPHABET = string.ascii_uppercase + string.digits  # exclude 0,O,1,I,L for readability
_SAFE_ALPHABET = "".join(c for c in _ALPHABET if c not in "0O1IL")


def _generate_code() -> str:
    """Generate a 12-char human-friendly code like 'SCHX-9YQT-5K2P'."""
    raw = "".join(secrets.choice(_SAFE_ALPHABET) for _ in range(12))
    return f"{raw[:4]}-{raw[4:8]}-{raw[8:]}"


def _normalize(code: str) -> str:
    return (code or "").strip().upper().replace(" ", "")


def _course_tokens(price_usd: float | int | None) -> int:
    """Convert a course USD price into a whole-token cost (round up)."""
    if not price_usd or price_usd <= 0:
        return 0
    return math.ceil(price_usd / TOKEN_VALUE_USD)


async def mint_one_code(
    *,
    db,
    token_value: int = 1,
    source: str = "gumroad_token",
) -> str:
    """
    Mint and persist a single bearer-instrument code. Used by the
    Gumroad PING handler when a token sale arrives, so we can email
    the buyer their code without making an internal HTTP call.
    """
    now = datetime.now(timezone.utc).isoformat()
    for _ in range(5):
        code = _generate_code()
        if not await db.redemption_codes.find_one({"code": code}, {"_id": 1}):
            break
    await db.redemption_codes.insert_one({
        "code": code,
        "token_value": token_value,
        "tokens_remaining": token_value,
        "status": "unused",
        "created_at": now,
        "source": source,
        "redemptions": [],
    })
    logger.info(
        "Minted bearer code=%s value=%d tokens source=%s",
        code, token_value, source,
    )
    return code


# =====================================================================
# Public — student spends from a code against a chosen course
# =====================================================================

@router.post("/code")
async def redeem_code(payload: RedeemRequest):
    """
    Student-facing redemption: spend tokens from a bearer code against
    a chosen course. Verifies (1) code authenticity, (2) sufficient
    balance, (3) course exists. Deducts cost from balance. Returns
    remaining tokens so the UI can show "X tokens left on this code."

    Status codes:
      200 — redeemed successfully (or already redeemed on this course)
      400 — code missing / invalid request shape
      402 — insufficient token balance (HTTP "Payment Required")
      404 — code not recognized OR course not found
    """
    if _db is None:
        raise HTTPException(500, "Database not ready")

    code = _normalize(payload.code)
    if not code:
        raise HTTPException(400, "Code is required")

    doc = await _db.redemption_codes.find_one({"code": code}, {"_id": 0})
    if not doc:
        raise HTTPException(404, "That code isn't recognized. Check for typos.")

    # Look up the course to determine its token cost
    course = await _db.courses.find_one(
        {"course_id": payload.course_id},
        {"_id": 0, "course_id": 1, "title": 1, "price": 1},
    )
    if not course:
        raise HTTPException(404, "Course not found.")

    course_cost = _course_tokens(course.get("price"))
    if course_cost == 0:
        # Free course — no token spend needed, but we still grant access
        # for parity (so the redemption email + enrollment record fire).
        course_cost = 0

    # Legacy migration: codes minted before the bearer model don't have
    # token_value / tokens_remaining. Treat any pre-migration "unused"
    # code as a single-use ticket worth exactly the requested course's
    # cost. Treat "redeemed" legacy codes as fully spent.
    legacy = "token_value" not in doc
    if legacy:
        if doc.get("status") == "redeemed":
            raise HTTPException(409, "This code was already redeemed.")
        tokens_remaining = course_cost  # legacy code unlocks exactly this one course
        token_value = course_cost
    else:
        tokens_remaining = int(doc.get("tokens_remaining", 0))
        token_value = int(doc.get("token_value", 0))

    # Idempotent re-redemption: if this code has already been spent on
    # this exact course, just return 200 (don't double-charge).
    prior = [r for r in doc.get("redemptions", []) if r.get("course_id") == payload.course_id]
    if prior:
        return {
            "redeemed": True,
            "course_id": payload.course_id,
            "course_title": course.get("title"),
            "course_tokens": course_cost,
            "tokens_remaining": tokens_remaining,
            "already_redeemed": True,
            "message": "You already have access to this course.",
        }

    if tokens_remaining < course_cost:
        raise HTTPException(
            402,
            f"This code has {tokens_remaining} tokens — you need {course_cost} to unlock this course.",
        )

    now = datetime.now(timezone.utc).isoformat()
    new_remaining = tokens_remaining - course_cost
    update_doc = {
        "$set": {
            "tokens_remaining": new_remaining,
            "token_value": token_value,
            "status": "spent" if new_remaining == 0 else "partial",
            "last_redeemed_at": now,
        },
        "$push": {
            "redemptions": {
                "course_id": payload.course_id,
                "course_tokens": course_cost,
                "granted_at": now,
                "email": (payload.email or "").strip().lower() or None,
            },
        },
    }
    await _db.redemption_codes.update_one({"code": code}, update_doc)

    # Enrollment record — single source of truth for "this person has access"
    await _db.course_enrollments.insert_one({
        "course_id": payload.course_id,
        "email": (payload.email or "").strip().lower() or None,
        "granted_at": now,
        "source": "redeem_code",
        "code": code,
        "tokens_spent": course_cost,
    })

    # Confirmation email (best-effort)
    email_result = {"sent": False, "reason": "no_email_provided"}
    if payload.email:
        try:
            email_result = await send_redemption_confirmation_email(
                code=code,
                customer_email=payload.email,
                course_id=payload.course_id,
                course_title=course.get("title"),
            )
        except Exception as exc:
            logger.error("Redemption confirmation email error (code=%s): %s", code, exc)
            email_result = {"sent": False, "reason": str(exc)}

    logger.info(
        "Spent code=%s value=%d → course=%s cost=%d remaining=%d",
        code, token_value, payload.course_id, course_cost, new_remaining,
    )
    return {
        "redeemed": True,
        "course_id": payload.course_id,
        "course_title": course.get("title"),
        "course_tokens": course_cost,
        "tokens_remaining": new_remaining,
        "message": (
            f"Access granted. You have {new_remaining} tokens left on this code."
            if new_remaining > 0
            else "Access granted. This code is now fully spent."
        ),
        "email": email_result,
    }


# =====================================================================
# Public — wallet balance check (read-only, no spend)
# =====================================================================

@router.get("/balance/{code}")
async def code_balance(code: str):
    """
    Read-only balance check for a bearer code. Used by the Token Wallet
    widget to display current tokens without spending. Safe to expose
    publicly: the code IS the auth token; if you have it, you can read
    its balance. Returns 404 if unknown to avoid leaking via timing.
    """
    if _db is None:
        raise HTTPException(500, "Database not ready")
    normalized = _normalize(code)
    if not normalized:
        raise HTTPException(400, "Code is required")
    doc = await _db.redemption_codes.find_one({"code": normalized}, {"_id": 0})
    if not doc:
        raise HTTPException(404, "Code not recognized.")
    # Legacy codes (no token_value) report as 0/0 — still let UI show them
    return {
        "code": normalized,
        "token_value": int(doc.get("token_value", 0)),
        "tokens_remaining": int(doc.get("tokens_remaining", 0)),
        "status": doc.get("status", "unknown"),
        "redemptions": doc.get("redemptions", []),
    }


# =====================================================================
# Admin — Architect issues new codes (secret-gated)
# =====================================================================

@router.post("/issue")
async def issue_codes(
    payload: IssueRequest,
    x_admin_secret: Optional[str] = Header(default=None),
):
    """
    Mint N new codes. Requires the REDEEM_ADMIN_SECRET header to match
    the value set in /app/backend/.env. Used by the Architect to
    bulk-issue codes for a Gumroad $5 product, or to gift codes
    directly to students who can't afford the full price.
    """
    if _db is None:
        raise HTTPException(500, "Database not ready")

    expected = (os.environ.get("REDEEM_ADMIN_SECRET", "") or "").strip()
    if not expected or x_admin_secret != expected:
        raise HTTPException(401, "Unauthorized")

    now = datetime.now(timezone.utc).isoformat()
    docs = []
    issued = []
    token_value = payload.token_value

    def _new_row(code_value: str):
        return {
            "code": code_value,
            "token_value": token_value,
            "tokens_remaining": token_value,
            "status": "unused",
            "created_at": now,
            "source": payload.source,
            "redemptions": [],
        }

    # Architect-supplied custom codes path (daily date-codes etc.)
    if payload.custom_codes:
        for raw in payload.custom_codes:
            code = _normalize(raw)
            if not code:
                continue
            existing = await _db.redemption_codes.find_one({"code": code}, {"_id": 1})
            if existing:
                # Duplicate — skip, don't error. Idempotent issuance.
                continue
            docs.append(_new_row(code))
            issued.append(code)
    else:
        for _ in range(payload.count):
            # Retry a couple times if the random code collides (vanishingly rare)
            for _ in range(3):
                code = _generate_code()
                if not await _db.redemption_codes.find_one({"code": code}, {"_id": 1}):
                    break
            docs.append(_new_row(code))
            issued.append(code)

    if docs:
        await _db.redemption_codes.insert_many(docs)

    logger.info(
        "Issued %d bearer codes (token_value=%d each, source=%s)",
        len(issued), token_value, payload.source,
    )
    return {
        "issued": len(issued),
        "codes": issued,
        "token_value": token_value,
        "total_tokens_minted": token_value * len(issued),
    }


# =====================================================================
# Public stats
# =====================================================================

@router.get("/stats")
async def redeem_stats():
    if _db is None:
        raise HTTPException(500, "Database not ready")
    pipeline = [
        {"$group": {
            "_id": None,
            "codes_minted": {"$sum": 1},
            "tokens_minted": {"$sum": {"$ifNull": ["$token_value", 0]}},
            "tokens_remaining": {"$sum": {"$ifNull": ["$tokens_remaining", 0]}},
            "fully_spent": {"$sum": {"$cond": [{"$eq": ["$status", "spent"]}, 1, 0]}},
            "partial": {"$sum": {"$cond": [{"$eq": ["$status", "partial"]}, 1, 0]}},
        }},
    ]
    agg = await _db.redemption_codes.aggregate(pipeline).to_list(1)
    if not agg:
        return {
            "codes_minted": 0,
            "tokens_minted": 0,
            "tokens_remaining": 0,
            "tokens_spent": 0,
            "fully_spent": 0,
            "partial": 0,
        }
    row = agg[0]
    return {
        "codes_minted": row["codes_minted"],
        "tokens_minted": row["tokens_minted"],
        "tokens_remaining": row["tokens_remaining"],
        "tokens_spent": row["tokens_minted"] - row["tokens_remaining"],
        "fully_spent": row["fully_spent"],
        "partial": row["partial"],
    }
