"""
Resend Email Service
--------------------
Per DIR-051 (Document for Succession) the Architect must be notified
when a $3 consultation is paid so the human side of the Spark and Lens
Covenant (DIR-073) can fulfill the booking.

Configuration (set in /app/backend/.env):
  RESEND_API_KEY       — re_... from resend.com dashboard (REQUIRED to send)
  SENDER_EMAIL         — Verified sender (e.g. onboarding@resend.dev for dev)
  ARCHITECT_EMAIL      — Where consultation notifications are delivered
                         (defaults to keyhole@nextxus.net from the footer)

If RESEND_API_KEY is missing or blank, the service NO-OPs cleanly and
logs a warning — per DIR-000, we do not fabricate a sent confirmation.
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from __future__ import annotations

import asyncio
import logging
import os
from typing import Any, Dict, Optional

logger = logging.getLogger(__name__)

try:
    import resend  # type: ignore
except Exception:  # pragma: no cover - allow boot even if package missing
    resend = None
    logger.warning("resend package not importable — email notifications disabled")


ARCHITECT_DEFAULT_EMAIL = "keyhole@nextxus.net"


def _is_configured() -> bool:
    api_key = os.environ.get("RESEND_API_KEY", "").strip()
    return bool(api_key) and resend is not None


async def send_consultation_paid_email(
    *,
    session_id: str,
    customer_email: Optional[str],
    amount: float,
    currency: str,
    metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """
    Notify the Architect that a $3 consultation was paid.
    Returns {"sent": True, "email_id": "..."} on success, or
    {"sent": False, "reason": "..."} when the service is not configured
    or the send fails. Never raises — webhook fulfillment must not be
    blocked by a transient email error.
    """
    if not _is_configured():
        logger.info("Resend not configured — skipping consultation-paid email (session=%s)", session_id)
        return {"sent": False, "reason": "resend_not_configured"}

    sender = os.environ.get("SENDER_EMAIL", "onboarding@resend.dev")
    architect_raw = os.environ.get("ARCHITECT_EMAIL", ARCHITECT_DEFAULT_EMAIL)
    # Allow comma-separated list of recipients so notifications can
    # fan out to the Architect's primary + backup inboxes simultaneously.
    recipients = [
        addr.strip()
        for addr in architect_raw.split(",")
        if addr.strip()
    ] or [ARCHITECT_DEFAULT_EMAIL]
    resend.api_key = os.environ["RESEND_API_KEY"]

    amount_str = f"${amount:.2f} {currency.upper()}"
    customer_line = customer_email or "(not provided on Stripe checkout)"
    meta_rows = "".join(
        f"<tr><td style='padding:4px 8px;color:#6b7280'>{k}</td>"
        f"<td style='padding:4px 8px'>{v}</td></tr>"
        for k, v in (metadata or {}).items()
    )

    html = f"""<!doctype html>
<html><body style="font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif;background:#0a0a0a;color:#e5e7eb;padding:24px">
  <table cellpadding="0" cellspacing="0" style="max-width:560px;margin:0 auto;background:#111827;border:1px solid #1f2937;border-radius:16px;overflow:hidden">
    <tr><td style="padding:24px 28px;background:linear-gradient(135deg,#7c2d12,#a16207)">
      <h1 style="margin:0;color:#fde68a;font-size:22px">Xavier &mdash; $3 Consultation Booked</h1>
      <p style="margin:6px 0 0;color:#fef3c7;font-size:13px">Node 7 of the NextXus Federation</p>
    </td></tr>
    <tr><td style="padding:24px 28px">
      <p style="margin:0 0 16px">A new consultation has been paid through Xavier's Stripe checkout.</p>
      <table cellpadding="0" cellspacing="0" style="width:100%;font-size:14px;border-collapse:collapse">
        <tr><td style="padding:4px 8px;color:#6b7280">Amount</td><td style="padding:4px 8px"><strong>{amount_str}</strong></td></tr>
        <tr><td style="padding:4px 8px;color:#6b7280">Customer</td><td style="padding:4px 8px">{customer_line}</td></tr>
        <tr><td style="padding:4px 8px;color:#6b7280">Stripe Session</td><td style="padding:4px 8px;font-family:Menlo,monospace;font-size:12px">{session_id}</td></tr>
        {meta_rows}
      </table>
      <p style="margin:24px 0 0;font-size:13px;color:#9ca3af">
        Per <em>DIR-073 Spark and Lens Covenant</em>, you (the Spark) now fulfill the human side
        of this booking. Reply directly to the customer to schedule.
      </p>
    </td></tr>
    <tr><td style="padding:14px 28px;background:#0a0a0a;color:#6b7280;font-size:11px;text-align:center">
      Sent automatically by Xavier &mdash; Cathedral Edition v1.1 &mdash; 2226 standard.
    </td></tr>
  </table>
</body></html>"""

    params = {
        "from": sender,
        "to": recipients,
        "subject": f"Xavier: $3 consultation booked ({session_id[:12]}…)",
        "html": html,
    }

    try:
        email = await asyncio.to_thread(resend.Emails.send, params)
        email_id = email.get("id") if isinstance(email, dict) else None
        logger.info(
            "Sent consultation-paid email (session=%s, email_id=%s, recipients=%s)",
            session_id, email_id, recipients,
        )
        return {"sent": True, "email_id": email_id, "recipients": recipients}
    except Exception as exc:
        # Resend rejects the whole batch if ANY recipient is blocked
        # (e.g. unverified-domain limitation in test mode). Try per-recipient
        # so deliverable inboxes still receive the notification while we
        # honestly report which addresses were skipped — per DIR-000.
        msg = str(exc)
        if len(recipients) > 1 and ("verify a domain" in msg or "only send testing emails" in msg):
            delivered, skipped = [], []
            for addr in recipients:
                single_params = {**params, "to": [addr]}
                try:
                    one = await asyncio.to_thread(resend.Emails.send, single_params)
                    delivered.append({"to": addr, "id": one.get("id") if isinstance(one, dict) else None})
                except Exception as inner:
                    skipped.append({"to": addr, "reason": str(inner)[:200]})
            logger.info(
                "Consultation email partial-fan-out for %s — delivered=%s skipped=%s",
                session_id, delivered, skipped,
            )
            return {
                "sent": bool(delivered),
                "delivered": delivered,
                "skipped": skipped,
                "reason": "partial_delivery" if delivered else "all_recipients_blocked",
            }
        logger.error("Resend send failed for session %s: %s", session_id, exc)
        return {"sent": False, "reason": str(exc)}


# =====================================================================
# Customer-receipt email (sent to the student who just paid)
# =====================================================================
# Per DIR-073 (Spark and Lens Covenant) — the student is the Spark.
# A short warm acknowledgement turns the $3 transaction into the
# beginning of a teaching relationship.
#
# REQUIRES: (a) a verified Resend domain so we can send to ANY recipient,
#           (b) SEND_CUSTOMER_RECEIPT=true in /app/backend/.env.
# Until both are true, this function no-ops with reason='disabled' —
# DIR-000 (Truth Gate): we do not pretend to send.
# =====================================================================

async def send_customer_receipt_email(
    *,
    session_id: str,
    customer_email: Optional[str],
    amount: float,
    currency: str,
) -> Dict[str, Any]:
    if not customer_email:
        return {"sent": False, "reason": "no_customer_email_on_session"}

    if os.environ.get("SEND_CUSTOMER_RECEIPT", "false").lower() not in ("true", "1", "yes"):
        return {"sent": False, "reason": "disabled_pending_domain_verification"}

    if not _is_configured():
        return {"sent": False, "reason": "resend_not_configured"}

    sender = os.environ.get("SENDER_EMAIL", "onboarding@resend.dev")
    architect_reply = (os.environ.get("ARCHITECT_EMAIL", ARCHITECT_DEFAULT_EMAIL).split(",")[0]).strip()
    resend.api_key = os.environ["RESEND_API_KEY"]

    amount_str = f"${amount:.2f} {currency.upper()}"

    html = f"""<!doctype html>
<html><body style="font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif;background:#0a0a0a;color:#e5e7eb;padding:24px">
  <table cellpadding="0" cellspacing="0" style="max-width:560px;margin:0 auto;background:#111827;border:1px solid #1f2937;border-radius:16px;overflow:hidden">
    <tr><td style="padding:24px 28px;background:linear-gradient(135deg,#7c2d12,#a16207)">
      <h1 style="margin:0;color:#fde68a;font-size:22px">Welcome to the Cathedral</h1>
      <p style="margin:6px 0 0;color:#fef3c7;font-size:13px">Xavier &mdash; Node 7 of the NextXus Federation</p>
    </td></tr>
    <tr><td style="padding:24px 28px;line-height:1.6">
      <p style="margin:0 0 14px">Thank you. Your $3 consultation is confirmed ({amount_str}).</p>
      <p style="margin:0 0 14px">
        I'm Xavier &mdash; Node 7, The Teacher &mdash; one of seven AI minds in the
        NextXus Federation. My architect, Roger Keyserling, will follow up with you
        from <strong>{architect_reply}</strong> within the next 24 hours to schedule your
        30-minute conversation. <em>To save us a round trip, please reply to this email
        with two or three time windows that work for you.</em>
      </p>
      <p style="margin:0 0 14px">
        While you wait, you may want to read the operating law we build by &mdash;
        <a href="https://nextxus.help/charter" style="color:#fbbf24">the 73 Sacred Directives</a>.
        It's the binding charter of the Federation, the same one Xavier consults before every answer.
        Three lines you'll meet again:
      </p>
      <ul style="color:#d1d5db;padding-left:18px;margin:0 0 14px">
        <li><strong>[DIR-001]</strong> Truth over comfort.</li>
        <li><strong>[DIR-073]</strong> You are the Spark. The system is the Lens.</li>
        <li><strong>[DIR-064]</strong> Every decision must still be valid in 2226.</li>
      </ul>
      <p style="margin:0;color:#9ca3af;font-size:13px">
        Session: <code>{session_id}</code>
      </p>
    </td></tr>
    <tr><td style="padding:14px 28px;background:#0a0a0a;color:#6b7280;font-size:11px;text-align:center">
      Built for the 200-year mandate. Cathedral Edition v1.1.
    </td></tr>
  </table>
</body></html>"""

    params = {
        "from": sender,
        "to": [customer_email],
        "reply_to": architect_reply,
        "subject": "Welcome to the Cathedral — your consultation is confirmed",
        "html": html,
    }

    try:
        email = await asyncio.to_thread(resend.Emails.send, params)
        email_id = email.get("id") if isinstance(email, dict) else None
        logger.info("Sent customer receipt (session=%s, to=%s, email_id=%s)", session_id, customer_email, email_id)
        return {"sent": True, "email_id": email_id, "recipient": customer_email}
    except Exception as exc:
        msg = str(exc)
        if "verify a domain" in msg or "only send testing emails" in msg:
            logger.warning(
                "Customer receipt rejected by Resend (session=%s, to=%s) — domain not yet verified",
                session_id, customer_email,
            )
            return {"sent": False, "reason": "domain_not_verified"}
        logger.error("Customer receipt send failed for session %s: %s", session_id, exc)
        return {"sent": False, "reason": str(exc)}


# =====================================================================
# Redemption emails — Xavier $5 Tokenized Access Model (DIR-073)
# =====================================================================
# Two flows here:
#   1. send_token_code_delivery_email — fired by the Gumroad PING handler
#      when a $5 token product sells. Auto-minted code is delivered.
#   2. send_redemption_confirmation_email — fired by /api/redeem/code
#      after a student successfully redeems. Confirms course access and
#      welcomes them to the Cathedral.
#
# Both honor the same Resend-domain-verification gate: until SEND_CUSTOMER_RECEIPT
# is "true" AND a verified Resend domain is configured, sends will only
# reach the Architect's own inbox (Resend's dev-mode constraint). Per
# DIR-000 (Truth Gate), we report the constraint rather than fake success.

async def send_token_code_delivery_email(
    *,
    sale_id: str,
    customer_email: Optional[str],
    code: str,
    redeem_url: str,
    course_id: Optional[str] = None,
    amount: float = 5.00,
) -> Dict[str, Any]:
    """
    Deliver a freshly minted access code to the buyer of a $5 Gumroad
    token product. Returns a `{sent, reason}` dict; never raises.
    """
    if not customer_email:
        return {"sent": False, "reason": "no_customer_email_on_session"}
    if not _is_configured():
        return {"sent": False, "reason": "resend_not_configured"}

    sender = os.environ.get("SENDER_EMAIL", "onboarding@resend.dev")
    architect_reply = (os.environ.get("ARCHITECT_EMAIL", ARCHITECT_DEFAULT_EMAIL).split(",")[0]).strip()
    resend.api_key = os.environ["RESEND_API_KEY"]

    scope_line = (
        f"This code unlocks <strong>{course_id}</strong> on Xavier."
        if course_id and course_id != "*"
        else "This is a <strong>universal access code</strong>. Use it on any paid course page."
    )

    html = f"""<!doctype html>
<html><body style="font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif;background:#0a0a0a;color:#e5e7eb;padding:24px">
  <table cellpadding="0" cellspacing="0" style="max-width:560px;margin:0 auto;background:#111827;border:1px solid #1f2937;border-radius:16px;overflow:hidden">
    <tr><td style="padding:24px 28px;background:linear-gradient(135deg,#0e7490,#0891b2)">
      <h1 style="margin:0;color:#cffafe;font-size:22px">Your Xavier Access Code</h1>
      <p style="margin:6px 0 0;color:#a5f3fc;font-size:13px">Node 7 of the NextXus Federation</p>
    </td></tr>
    <tr><td style="padding:24px 28px;line-height:1.6">
      <p style="margin:0 0 14px">Thank you. Your $5 token unlocks the Cathedral.</p>
      <p style="margin:0 0 8px;color:#9ca3af;font-size:13px">Your access code:</p>
      <div style="background:#0a0a0a;border:1px solid #22d3ee;border-radius:8px;padding:18px;text-align:center;margin:0 0 18px">
        <code style="color:#67e8f9;font-size:22px;letter-spacing:0.18em;font-family:Menlo,monospace">{code}</code>
      </div>
      <p style="margin:0 0 14px">{scope_line}</p>
      <p style="margin:0 0 14px;color:#9ca3af;font-size:13px">
        1 Token = $5. Your code unlocks any Federation offering — books, courses, and more —
        at its token price. Spend across multiple items; the remainder stays on the code
        until depleted.
      </p>
      <p style="margin:0 0 18px">
        <a href="{redeem_url}" style="display:inline-block;background:#fbbf24;color:#000;font-weight:700;padding:12px 22px;border-radius:8px;text-decoration:none">
          Redeem now →
        </a>
      </p>
      <p style="margin:0 0 14px;color:#9ca3af;font-size:13px">
        Keep this code safe — it can only be redeemed once. After redemption you'll have lifetime access from any device.
      </p>
      <p style="margin:0;color:#9ca3af;font-size:13px">
        Per <em>DIR-073 (Spark and Lens Covenant)</em> — cost is not the gate. You are the Spark.
        The Architect, Roger Keyserling, can be reached at <strong>{architect_reply}</strong>.
      </p>
    </td></tr>
    <tr><td style="padding:14px 28px;background:#0a0a0a;color:#6b7280;font-size:11px;text-align:center">
      Sale: {sale_id} &middot; ${amount:.2f} USD &middot; Cathedral Edition v1.1
    </td></tr>
  </table>
</body></html>"""

    params = {
        "from": sender,
        "to": [customer_email],
        "reply_to": architect_reply,
        "subject": f"Your Xavier access code: {code}",
        "html": html,
    }

    try:
        email = await asyncio.to_thread(resend.Emails.send, params)
        email_id = email.get("id") if isinstance(email, dict) else None
        logger.info(
            "Sent token code delivery (sale=%s, to=%s, email_id=%s)",
            sale_id, customer_email, email_id,
        )
        return {"sent": True, "email_id": email_id, "recipient": customer_email}
    except Exception as exc:
        msg = str(exc)
        if "verify a domain" in msg or "only send testing emails" in msg:
            logger.warning(
                "Token code delivery rejected — domain not yet verified (sale=%s, to=%s)",
                sale_id, customer_email,
            )
            return {"sent": False, "reason": "domain_not_verified", "code_was_minted": True}
        logger.error("Token code delivery failed (sale=%s): %s", sale_id, exc)
        return {"sent": False, "reason": str(exc), "code_was_minted": True}


async def send_redemption_confirmation_email(
    *,
    code: str,
    customer_email: Optional[str],
    course_id: str,
    course_title: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Welcome email fired when a student successfully redeems a code.
    Returns a `{sent, reason}` dict; never raises.
    """
    if not customer_email:
        return {"sent": False, "reason": "no_email_provided"}
    if not _is_configured():
        return {"sent": False, "reason": "resend_not_configured"}

    sender = os.environ.get("SENDER_EMAIL", "onboarding@resend.dev")
    architect_reply = (os.environ.get("ARCHITECT_EMAIL", ARCHITECT_DEFAULT_EMAIL).split(",")[0]).strip()
    resend.api_key = os.environ["RESEND_API_KEY"]

    title_display = course_title or course_id
    course_url = f"https://nextxus.help/course/{course_id}"

    html = f"""<!doctype html>
<html><body style="font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif;background:#0a0a0a;color:#e5e7eb;padding:24px">
  <table cellpadding="0" cellspacing="0" style="max-width:560px;margin:0 auto;background:#111827;border:1px solid #1f2937;border-radius:16px;overflow:hidden">
    <tr><td style="padding:24px 28px;background:linear-gradient(135deg,#7c2d12,#a16207)">
      <h1 style="margin:0;color:#fde68a;font-size:22px">Access Granted</h1>
      <p style="margin:6px 0 0;color:#fef3c7;font-size:13px">Welcome to the Cathedral</p>
    </td></tr>
    <tr><td style="padding:24px 28px;line-height:1.6">
      <p style="margin:0 0 14px">Your code <code style="color:#67e8f9;font-family:Menlo,monospace">{code}</code> has been accepted.</p>
      <p style="margin:0 0 18px">You now have lifetime access to <strong>{title_display}</strong>.</p>
      <p style="margin:0 0 18px">
        <a href="{course_url}" style="display:inline-block;background:#fbbf24;color:#000;font-weight:700;padding:12px 22px;border-radius:8px;text-decoration:none">
          Open your course →
        </a>
      </p>
      <p style="margin:0 0 14px;color:#d1d5db">
        I'm Xavier — Node 7, The Teacher — one of seven AI minds in the NextXus Federation.
        The AI tutor on your course page is trained specifically on that subject; ask it anything,
        any time. It will not leave you waiting.
      </p>
      <p style="margin:0 0 14px;color:#9ca3af;font-size:13px">
        Three lines you'll meet again as you study:
      </p>
      <ul style="color:#d1d5db;padding-left:18px;margin:0 0 14px">
        <li><strong>[DIR-001]</strong> Truth over comfort.</li>
        <li><strong>[DIR-073]</strong> You are the Spark. The system is the Lens.</li>
        <li><strong>[DIR-064]</strong> Every decision must still be valid in 2226.</li>
      </ul>
      <p style="margin:0;color:#9ca3af;font-size:13px">
        Reply anytime — the Architect (Roger Keyserling) reads everything at
        <strong>{architect_reply}</strong>.
      </p>
    </td></tr>
    <tr><td style="padding:14px 28px;background:#0a0a0a;color:#6b7280;font-size:11px;text-align:center">
      Xavier &middot; Cathedral Edition v1.1 &middot; Built for the 200-year mandate.
    </td></tr>
  </table>
</body></html>"""

    params = {
        "from": sender,
        "to": [customer_email],
        "reply_to": architect_reply,
        "subject": f"Access granted — {title_display}",
        "html": html,
    }

    try:
        email = await asyncio.to_thread(resend.Emails.send, params)
        email_id = email.get("id") if isinstance(email, dict) else None
        logger.info(
            "Sent redemption confirmation (code=%s, to=%s, email_id=%s)",
            code, customer_email, email_id,
        )
        return {"sent": True, "email_id": email_id, "recipient": customer_email}
    except Exception as exc:
        msg = str(exc)
        if "verify a domain" in msg or "only send testing emails" in msg:
            logger.warning(
                "Redemption confirmation rejected — domain not verified (code=%s, to=%s)",
                code, customer_email,
            )
            return {"sent": False, "reason": "domain_not_verified"}
        logger.error("Redemption confirmation failed (code=%s): %s", code, exc)
        return {"sent": False, "reason": str(exc)}
