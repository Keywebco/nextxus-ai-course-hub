"""
Stripe Checkout — $3.00 Consultation
------------------------------------
Implements the secure payment flow described in the Emergent Stripe
playbook plus Resend email notification on payment fulfillment.

  POST /api/payments/consultation/checkout   — create checkout session
  GET  /api/payments/consultation/status/:id — poll session status
  GET  /api/payments/consultation/stats      — public counter
  POST /api/webhook/stripe                   — Stripe webhook handler
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from __future__ import annotations

import logging
import os
from datetime import datetime, timedelta, timezone
from typing import Optional

from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel

from emergentintegrations.payments.stripe.checkout import (  # type: ignore
    CheckoutSessionRequest,
    CheckoutSessionResponse,
    CheckoutStatusResponse,
    StripeCheckout,
)

from services.email_service import (
    send_consultation_paid_email,
    send_customer_receipt_email,
)

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/payments", tags=["payments"])

db = None


def init_payment_routes_db(database):
    global db
    db = database


PACKAGES = {
    "consultation_3usd": {
        "amount": 3.00,
        "currency": "usd",
        "description": "30-minute Xavier consultation with Roger Keyserling, Architect of the NextXus Federation",
    }
}


class CheckoutRequestBody(BaseModel):
    package_id: str
    origin_url: str
    email: Optional[str] = None


def _get_stripe_client(request: Request) -> StripeCheckout:
    api_key = os.environ.get("STRIPE_API_KEY")
    if not api_key:
        raise HTTPException(500, "Stripe is not configured on this server")
    host_url = str(request.base_url).rstrip("/")
    webhook_url = f"{host_url}/api/webhook/stripe"
    return StripeCheckout(api_key=api_key, webhook_url=webhook_url)


async def _fulfill_and_notify(session_id: str, txn: dict, event_metadata: Optional[dict] = None):
    """Idempotent fulfillment helper. Writes fulfilled=True + fulfilled_at,
    then fires the Resend notification (no-op if Resend unconfigured)."""
    if db is None or txn.get("fulfilled"):
        return
    await db.payment_transactions.update_one(
        {"session_id": session_id},
        {
            "$set": {
                "payment_status": "paid",
                "fulfilled": True,
                "fulfilled_at": datetime.now(timezone.utc).isoformat(),
            }
        },
    )
    customer_email = (txn.get("metadata") or {}).get("customer_email") or \
                     (event_metadata or {}).get("customer_email")
    await send_consultation_paid_email(
        session_id=session_id,
        customer_email=customer_email,
        amount=float(txn.get("amount", 0.0)),
        currency=txn.get("currency", "usd"),
        metadata=txn.get("metadata") or {},
    )
    # Customer-facing receipt (no-ops until SEND_CUSTOMER_RECEIPT=true and
    # a Resend domain is verified). Fires in parallel with the architect note
    # so a slow customer-side send never blocks the architect notification.
    await send_customer_receipt_email(
        session_id=session_id,
        customer_email=customer_email,
        amount=float(txn.get("amount", 0.0)),
        currency=txn.get("currency", "usd"),
    )
    logger.info("Consultation fulfilled & notification dispatched for %s", session_id)


@router.post("/consultation/checkout")
async def create_consultation_checkout(body: CheckoutRequestBody, request: Request):
    if body.package_id not in PACKAGES:
        raise HTTPException(400, "Unknown package")

    pkg = PACKAGES[body.package_id]
    origin = body.origin_url.rstrip("/")
    success_url = f"{origin}/consultation/success?session_id={{CHECKOUT_SESSION_ID}}"
    cancel_url = f"{origin}/consultation/cancel"

    metadata = {
        "source": "scholar_web",
        "package_id": body.package_id,
        "node": "scholar_node_7",
    }
    if body.email:
        metadata["customer_email"] = body.email

    stripe_checkout = _get_stripe_client(request)
    checkout_request = CheckoutSessionRequest(
        amount=pkg["amount"],
        currency=pkg["currency"],
        success_url=success_url,
        cancel_url=cancel_url,
        metadata=metadata,
    )
    session: CheckoutSessionResponse = await stripe_checkout.create_checkout_session(checkout_request)

    if db is not None:
        await db.payment_transactions.insert_one(
            {
                "session_id": session.session_id,
                "package_id": body.package_id,
                "amount": pkg["amount"],
                "currency": pkg["currency"],
                "description": pkg["description"],
                "metadata": metadata,
                "payment_status": "pending",
                "status": "initiated",
                "fulfilled": False,
                "created_at": datetime.now(timezone.utc).isoformat(),
            }
        )

    return {"url": session.url, "session_id": session.session_id}


@router.get("/consultation/status/{session_id}")
async def get_consultation_status(session_id: str, request: Request):
    if db is None:
        raise HTTPException(500, "Database not ready")

    stripe_checkout = _get_stripe_client(request)
    try:
        status: CheckoutStatusResponse = await stripe_checkout.get_checkout_status(session_id)
    except HTTPException:
        raise
    except Exception as exc:
        msg = str(exc).lower()
        if "no such" in msg or "not found" in msg or "resource_missing" in msg:
            raise HTTPException(404, "Checkout session not found")
        logger.error("Stripe status lookup failed for %s: %s", session_id, exc)
        raise HTTPException(502, "Could not reach Stripe to verify session")

    txn = await db.payment_transactions.find_one(
        {"session_id": session_id}, {"_id": 0}
    )
    if not txn:
        raise HTTPException(404, "Transaction not found")

    if status.payment_status == "paid":
        await _fulfill_and_notify(session_id, txn, status.metadata)
    else:
        # Mirror non-paid intermediate states so the polling UI can render them
        await db.payment_transactions.update_one(
            {"session_id": session_id},
            {"$set": {"payment_status": status.payment_status, "status": status.status}},
        )

    return {
        "session_id": session_id,
        "payment_status": status.payment_status,
        "status": status.status,
        "amount_total": status.amount_total,
        "currency": status.currency,
        "metadata": status.metadata,
    }


@router.get("/consultation/stats")
async def get_consultation_stats():
    """Public counter for the home-page social-proof strip.
    Counts only fulfilled (paid) transactions — DIR-000 Truth Gate."""
    if db is None:
        raise HTTPException(500, "Database not ready")

    total = await db.payment_transactions.count_documents({"fulfilled": True})
    week_ago = (datetime.now(timezone.utc) - timedelta(days=7)).isoformat()
    week = await db.payment_transactions.count_documents(
        {"fulfilled": True, "fulfilled_at": {"$gte": week_ago}}
    )
    return {"paid_last_7_days": week, "paid_total": total}


# ----- Webhook ------------------------------------------------------------
webhook_router = APIRouter(tags=["payments"])


@webhook_router.post("/webhook/stripe")
async def stripe_webhook(request: Request):
    if db is None:
        raise HTTPException(500, "Database not ready")

    body = await request.body()
    signature = request.headers.get("Stripe-Signature", "")
    stripe_checkout = _get_stripe_client(request)
    event = await stripe_checkout.handle_webhook(body, signature)

    if event and getattr(event, "session_id", None) and event.payment_status == "paid":
        txn = await db.payment_transactions.find_one({"session_id": event.session_id})
        if txn:
            await _fulfill_and_notify(
                event.session_id, txn, getattr(event, "metadata", None) or {}
            )

    return {"received": True}
