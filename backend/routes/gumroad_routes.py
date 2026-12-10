"""
Gumroad Integration — PING webhook + sale registry
---------------------------------------------------
Gumroad is Xavier's active payment processor (replacing Stripe after the
Architect lost Stripe access to an affiliate-program issue).

Architecture:
- The frontend "Talk for $3" button reads GUMROAD_CONSULTATION_URL from the
  backend and redirects the user to Gumroad's hosted checkout.
- Gumroad handles all card/PayPal/Apple Pay processing.
- Gumroad emails the customer their receipt automatically.
- On every sale, Gumroad POSTs a "PING" to the URL configured in their
  dashboard (Settings → Advanced → Ping URL). We persist that PING into
  the `gumroad_sales` collection and fire the same architect-notification
  email we built for Stripe.

DIR-000 Truth Gate: until GUMROAD_CONSULTATION_URL is set in .env, the
frontend gracefully shows "Payment system being configured" rather than
pretending the flow works.

Endpoints:
  GET  /api/gumroad/consultation/url     — frontend reads this
  GET  /api/gumroad/stats                 — public counter
  POST /api/webhook/gumroad               — Gumroad PING handler
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from __future__ import annotations

import logging
import os
from datetime import datetime, timedelta, timezone
from typing import Optional

from fastapi import APIRouter, Form, HTTPException, Request

from services.email_service import (
    send_consultation_paid_email,
    send_customer_receipt_email,
    send_token_code_delivery_email,
)
from routes.redeem_routes import mint_one_code

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/gumroad", tags=["gumroad"])
webhook_router = APIRouter(tags=["gumroad"])

_db = None


def init_gumroad_routes_db(database):
    global _db
    _db = database


# =====================================================================
# Public endpoints (read-only)
# =====================================================================

@router.get("/consultation/url")
async def get_consultation_url():
    """
    Frontend reads this on mount and redirects the user to whichever
    Gumroad URL the Architect has configured. If unset, frontend renders
    a "configuring" state instead of a broken button.
    """
    url = (os.environ.get("GUMROAD_CONSULTATION_URL", "") or "").strip()
    return {
        "configured": bool(url),
        "url": url or None,
        "label": "30-min Xavier Consultation",
        "price_usd": 3.00,
        "note": (
            None if url
            else "Set GUMROAD_CONSULTATION_URL in /app/backend/.env to your "
                 "Gumroad product URL (e.g. https://yourname.gumroad.com/l/scholar-consult)."
        ),
    }


@router.get("/stats")
async def get_gumroad_stats():
    """Public consultation counter — counts paid Gumroad sales only."""
    if _db is None:
        raise HTTPException(500, "Database not ready")
    week_ago = (datetime.now(timezone.utc) - timedelta(days=7)).isoformat()
    total = await _db.gumroad_sales.count_documents({"product_slug": "scholar-consult"})
    week = await _db.gumroad_sales.count_documents(
        {"product_slug": "scholar-consult", "received_at": {"$gte": week_ago}}
    )
    return {"paid_last_7_days": week, "paid_total": total, "source": "gumroad"}


# =====================================================================
# PING webhook (form-encoded POST from Gumroad)
# =====================================================================

def _slug_from_permalink(permalink: Optional[str], product_url: Optional[str]) -> str:
    """Extract the slug after /l/ from a Gumroad permalink or full URL."""
    raw = (permalink or product_url or "").strip()
    if not raw:
        return ""
    if "/l/" in raw:
        slug = raw.split("/l/", 1)[1]
    else:
        slug = raw
    return slug.split("?", 1)[0].split("/", 1)[0]


@webhook_router.post("/webhook/gumroad")
async def gumroad_webhook(
    request: Request,
    sale_id: Optional[str] = Form(default=None),
    product_id: Optional[str] = Form(default=None),
    product_name: Optional[str] = Form(default=None),
    product_permalink: Optional[str] = Form(default=None),
    permalink: Optional[str] = Form(default=None),
    email: Optional[str] = Form(default=None),
    price: Optional[str] = Form(default=None),
    currency: Optional[str] = Form(default="usd"),
    full_name: Optional[str] = Form(default=None),
    test: Optional[str] = Form(default=None),
):
    """
    Gumroad PING handler.

    Optional shared secret: set GUMROAD_PING_SECRET in .env, then append
    `?secret=...` to the Ping URL in Gumroad. We reject mismatches.

    Idempotency: keyed on sale_id. Re-sends are recorded but only
    trigger emails once.
    """
    if _db is None:
        raise HTTPException(500, "Database not ready")

    # Architect-canonical name is GUMROAD_WEBHOOK_SECRET; legacy code
    # used GUMROAD_PING_SECRET. Accept either; canonical wins.
    expected_secret = (
        (os.environ.get("GUMROAD_WEBHOOK_SECRET", "") or "").strip()
        or (os.environ.get("GUMROAD_PING_SECRET", "") or "").strip()
    )
    if expected_secret:
        provided = (request.query_params.get("secret") or "").strip()
        if provided != expected_secret:
            logger.warning("Rejected Gumroad PING with bad secret (sale_id=%s)", sale_id)
            raise HTTPException(401, "Bad secret")

    if not sale_id:
        raise HTTPException(400, "Missing sale_id")

    try:
        amount = float(price) / 100.0 if price else 0.0  # Gumroad sends cents
    except ValueError:
        amount = 0.0

    slug = _slug_from_permalink(permalink, product_permalink)
    is_test = (test or "").lower() in ("true", "1")
    now = datetime.now(timezone.utc).isoformat()

    existing = await _db.gumroad_sales.find_one({"sale_id": sale_id}, {"_id": 0})
    sale_doc = {
        "sale_id": sale_id,
        "product_id": product_id,
        "product_name": product_name,
        "product_slug": slug,
        "email": email,
        "full_name": full_name,
        "amount": amount,
        "currency": (currency or "usd").lower(),
        "is_test": is_test,
        "received_at": now,
    }

    if existing:
        await _db.gumroad_sales.update_one(
            {"sale_id": sale_id},
            {"$set": {**sale_doc, "duplicate_ping": True}},
        )
        logger.info("Duplicate Gumroad PING for sale_id=%s — ignored emails", sale_id)
        return {"received": True, "duplicate": True}

    await _db.gumroad_sales.insert_one({**sale_doc, "fulfilled": True, "notified": False})

    # ──────────────────────────────────────────────────────────────
    # $5 Tokenized Access — if this sale is for the token product,
    # auto-mint a redemption code and email it to the buyer so they
    # can unlock any course on Xavier. DIR-073 Spark and Lens.
    # ──────────────────────────────────────────────────────────────
    token_slug = (os.environ.get("TOKEN_PRODUCT_SLUG", "") or "").strip()
    code_minted = None
    code_email_result = None
    if token_slug and slug == token_slug and email:
        try:
            # Bearer-instrument: code's face value = USD paid ÷ $5/token.
            # Architect directive 2026-05-27: Gumroad is the central bank;
            # the code is signed proof of N tokens authentically minted.
            from math import floor
            token_value = max(1, floor(amount / 5))
            code_minted = await mint_one_code(
                db=_db,
                token_value=token_value,
                source=f"gumroad:{sale_id}",
            )
            code_email_result = await send_token_code_delivery_email(
                sale_id=sale_id,
                customer_email=email,
                code=code_minted,
                redeem_url="https://nextxus.help/courses",
                course_id="*",
                amount=amount,
            )
            await _db.gumroad_sales.update_one(
                {"sale_id": sale_id},
                {"$set": {
                    "redemption_code": code_minted,
                    "redemption_code_token_value": token_value,
                    "redemption_code_email": code_email_result,
                }},
            )
        except Exception as exc:
            logger.error("Token auto-mint failed (sale=%s): %s", sale_id, exc)

    # Fire the same architect & customer emails we built for Stripe.
    try:
        await send_consultation_paid_email(
            session_id=sale_id,
            customer_email=email,
            amount=amount,
            currency=sale_doc["currency"],
            metadata={
                "source": "gumroad",
                "product_slug": slug,
                "product_name": product_name or "",
                "is_test": is_test,
                "full_name": full_name or "",
            },
        )
        await send_customer_receipt_email(
            session_id=sale_id,
            customer_email=email,
            amount=amount,
            currency=sale_doc["currency"],
        )
        await _db.gumroad_sales.update_one(
            {"sale_id": sale_id}, {"$set": {"notified": True}}
        )
    except Exception as exc:
        # DIR-000: log but never reject the PING (Gumroad will retry forever)
        logger.error("Gumroad PING notify error (sale_id=%s): %s", sale_id, exc)

    logger.info(
        "Gumroad sale recorded: sale_id=%s slug=%s amount=%.2f %s email=%s test=%s",
        sale_id, slug, amount, sale_doc["currency"], email, is_test,
    )
    return {"received": True, "duplicate": False}
