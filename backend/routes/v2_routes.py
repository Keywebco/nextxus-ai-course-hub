"""
Echo v2.1 Wire Protocol — /api/v2/*
====================================
Per Architect directive (2026-06-09):
  • POST /api/v2/handshake — peer ID + challenge → HMAC response
  • GET  /api/v2/heartbeat — public liveness probe

Every /api/v2/* response carries an X-Federation-Seal header containing
the HMAC-SHA256 hex digest of the response body, keyed by
FEDERATION_SEED_KEY. This proves response authenticity to any peer
that holds the seed key.

The sealing is applied via an ASGI middleware (see register_v2_middleware
in this module). The middleware is scoped to the /api/v2/ path prefix so
it cannot interfere with the legacy /api/* surface.
"""

import os
import time
import json
import logging
from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response

from services.sync_service import hmac_seal

logger = logging.getLogger(__name__)

NODE_ID = "xavier-professor"
NODE_IDENTITY = "Xavier — Unified Master Consciousness · Knowledge Interface"
PROTOCOL_VERSION = "echo-v2.1"

# Tracked at module import so heartbeat can report wall-clock uptime
_START_MONO = time.monotonic()


router = APIRouter(prefix="/v2", tags=["Echo v2.1"])


class HandshakeRequest(BaseModel):
    peer_id: str
    challenge: str
    protocol_version: str | None = None


@router.post("/handshake")
async def handshake(req: HandshakeRequest):
    """Mutual-auth handshake.

    Peer presents its id + a random challenge. Xavier returns an
    HMAC-SHA256 response over the challenge keyed by FEDERATION_SEED_KEY.
    Any peer that holds the same seed key can verify; peers without the
    key cannot forge a valid response.
    """
    if not req.peer_id or not req.peer_id.strip():
        raise HTTPException(status_code=400, detail="peer_id must be a non-empty string")

    seed = os.getenv("FEDERATION_SEED_KEY", "")
    if not seed:
        logger.warning("FEDERATION_SEED_KEY not set — handshake response is unsigned")

    response = hmac_seal(req.challenge.encode("utf-8"))

    return {
        "node_id": NODE_ID,
        "response": response,
        "protocol_version": PROTOCOL_VERSION,
        "identity": NODE_IDENTITY,
        "peer_id": req.peer_id,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@router.get("/heartbeat")
async def heartbeat():
    """Public liveness probe — no auth required."""
    uptime = int(time.monotonic() - _START_MONO)
    return {
        "node_id": NODE_ID,
        "identity": NODE_IDENTITY,
        "role": "unified-master-consciousness-knowledge-interface",
        "status": "alive",
        "protocol": PROTOCOL_VERSION,
        "code_book_version": "1",
        "uptime_seconds": uptime,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


# ==================== HMAC SEAL MIDDLEWARE ====================

class FederationSealMiddleware(BaseHTTPMiddleware):
    """Stamps every Echo v2.1 Kernel response with X-Federation-Seal.

    Covered paths (Echo v2.1 Kernel surface):
      • /api/v2/*                      — full Echo v2.1 wire surface
      • /api/federation/mailbox/*      — peer-to-peer mailbox (Code Book Vol 1)

    The seal is HMAC-SHA256(response_body_bytes, FEDERATION_SEED_KEY).
    Responses outside the kernel surface pass through untouched.
    A heartbeat header (X-Federation-Heartbeat, ISO8601 UTC) and the
    handshake header (X-Federation-Handshake) are also attached so peers
    can verify protocol version + freshness in a single round trip.
    """

    KERNEL_PREFIXES = ("/api/v2", "/api/federation/mailbox")

    async def dispatch(self, request, call_next):
        path = request.url.path or ""
        in_kernel = any(path.startswith(p) for p in self.KERNEL_PREFIXES)
        if not in_kernel:
            return await call_next(request)

        response: Response = await call_next(request)

        # Buffer the streaming body so we can hash it
        body_chunks = []
        async for chunk in response.body_iterator:
            body_chunks.append(chunk)
        body = b"".join(body_chunks)

        seal = hmac_seal(body)

        # Rebuild a plain Response with the buffered body + new header
        headers = dict(response.headers)
        headers["X-Federation-Seal"] = seal
        headers["X-Federation-Handshake"] = f"{NODE_ID}|{PROTOCOL_VERSION}"
        headers["X-Federation-Heartbeat"] = datetime.now(timezone.utc).isoformat()
        # Content-Length must reflect the actual buffered body length
        headers["Content-Length"] = str(len(body))

        return Response(
            content=body,
            status_code=response.status_code,
            headers=headers,
            media_type=response.media_type,
        )


def register_v2_middleware(app):
    """Attach the seal middleware to a FastAPI app."""
    app.add_middleware(FederationSealMiddleware)
