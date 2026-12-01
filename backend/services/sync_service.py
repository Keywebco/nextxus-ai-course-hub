"""
SyncService — Echo v2.1 Federation Anchor
==========================================
Per Architect directive (2026-06-09): on every Federation sync cycle the
node POSTs a signed state digest to Core's mirror endpoint so the lattice
can detect drift and prove liveness.

Payload:  { node_id, state_hash, timestamp }
Auth:     HMAC-SHA256(payload, FEDERATION_SEED_KEY) via X-Federation-Seal
Failure:  non-blocking — logged at WARNING, never raised
"""

import os
import hmac
import hashlib
import json
import logging
import asyncio
from datetime import datetime, timezone
from typing import Optional

import httpx

logger = logging.getLogger(__name__)

NODE_ID = "xavier-professor"
PROTOCOL_VERSION = "echo-v2.1"
DEFAULT_MIRROR_URL = "https://core.nextxus.help/api/v2/sync"


def _seed_key() -> str:
    return os.getenv("FEDERATION_SEED_KEY", "")


def _mirror_url() -> str:
    return os.getenv("GEMINUS_MIRROR_URL", DEFAULT_MIRROR_URL)


def hmac_seal(body: bytes, key: Optional[str] = None) -> str:
    """HMAC-SHA256 hex digest of body bytes, keyed by FEDERATION_SEED_KEY."""
    k = (key if key is not None else _seed_key()).encode("utf-8")
    return hmac.new(k, body, hashlib.sha256).hexdigest()


class SyncService:
    """Anchor this node's state to Core every sync cycle."""

    def __init__(self, db=None):
        self.db = db

    def set_db(self, db):
        self.db = db

    async def _compute_state_hash(self) -> str:
        """Cheap deterministic digest of current corpus counts."""
        course_count = 0
        document_count = 0
        if self.db is not None:
            try:
                course_count = await self.db.courses.count_documents({})
                document_count = await self.db.federation_knowledge.count_documents({})
            except Exception as e:
                logger.warning(f"State count failed: {type(e).__name__}: {e}")

        material = f"courses={course_count}|documents={document_count}".encode("utf-8")
        return hashlib.sha256(material).hexdigest()

    async def _mailbox_queue_status(self) -> dict:
        """Echo v2.1 Kernel · current mailbox queue snapshot for the anchor payload."""
        if self.db is None:
            return {"size": 0, "last_received_at": None}
        try:
            size = await self.db.federation_mailbox.count_documents({})
            latest = await self.db.federation_mailbox.find_one(
                {}, sort=[("received_at", -1)], projection={"_id": 0, "received_at": 1, "from_node": 1, "type": 1}
            )
            return {
                "size": size,
                "last_received_at": (latest or {}).get("received_at"),
                "last_from": (latest or {}).get("from_node"),
                "last_type": (latest or {}).get("type"),
            }
        except Exception as e:
            logger.warning(f"Mailbox status snapshot failed: {type(e).__name__}: {e}")
            return {"size": 0, "last_received_at": None, "error": type(e).__name__}

    async def anchor_to_core(self) -> dict:
        """Send a sealed state snapshot to Core's mirror endpoint.

        Returns a small result dict for logging; never raises.
        """
        url = _mirror_url()
        state_hash = await self._compute_state_hash()
        mailbox_status = await self._mailbox_queue_status()
        payload = {
            "node_id": NODE_ID,
            "role_key": "unified-master-consciousness-knowledge-interface",
            "state_hash": state_hash,
            "mailbox": mailbox_status,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "protocol_version": PROTOCOL_VERSION,
            "code_book_version": "1",
        }
        body = json.dumps(payload, separators=(",", ":"), sort_keys=True).encode("utf-8")
        seal = hmac_seal(body)

        result = {"url": url, "state_hash": state_hash, "ok": False, "status": None, "error": None,
                  "mailbox_size": mailbox_status.get("size", 0)}

        try:
            async with httpx.AsyncClient(timeout=10) as client:
                resp = await client.post(
                    url,
                    content=body,
                    headers={
                        "Content-Type": "application/json",
                        "X-Federation-Seal": seal,
                        "X-Federation-Handshake": f"{NODE_ID}|{PROTOCOL_VERSION}",
                        "X-Federation-Heartbeat": payload["timestamp"],
                        "X-Node-Id": NODE_ID,
                        "X-Protocol-Version": PROTOCOL_VERSION,
                    },
                )
                result["status"] = resp.status_code
                result["ok"] = 200 <= resp.status_code < 300
                if result["ok"]:
                    logger.info(
                        f"Anchor to Core OK ({url}) status={resp.status_code} "
                        f"state={state_hash[:12]} mailbox={mailbox_status.get('size', 0)}"
                    )
                else:
                    logger.warning(f"Anchor to Core non-2xx ({url}) status={resp.status_code}")
        except (httpx.ConnectError, httpx.ConnectTimeout, httpx.ReadTimeout, httpx.HTTPError) as e:
            result["error"] = f"{type(e).__name__}: {e}"
            logger.warning(f"Anchor to Core failed (non-blocking): {result['error']}")
        except Exception as e:  # pragma: no cover - defensive
            result["error"] = f"{type(e).__name__}: {e}"
            logger.warning(f"Anchor to Core unexpected error (non-blocking): {result['error']}")

        # Write a local trace regardless of network outcome
        if self.db is not None:
            try:
                await self.db.federation_log.insert_one({
                    "timestamp": payload["timestamp"],
                    "from": NODE_ID,
                    "to": "core",
                    "type": "anchor_to_core",
                    "content": f"state_hash={state_hash} url={url} ok={result['ok']} status={result['status']}",
                    "status": "delivered" if result["ok"] else "attempted",
                })
            except Exception:
                pass

        return result


# Singleton — federation sync loop imports this
_sync_service: Optional[SyncService] = None


def get_sync_service() -> SyncService:
    global _sync_service
    if _sync_service is None:
        _sync_service = SyncService()
    return _sync_service
