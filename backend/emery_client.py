"""
Official Emery Client — emery-4route/v2

Authenticated bootstrap protocol for federation nodes. Implements the four
canonical routes surfaced by the Emmy Board (nextxus.tech):

    GET  /api/emery/identity            — node identity + version
    GET  /api/emery/ping                — auth check
    POST /api/nexus/push                — receive pushes from Emmy Board
    GET  /api/nexus/stream/{identity}   — SSE stream (heartbeat + events)

Every route validates `X-Emery-Token` against EMERY_TOKEN. There is no legacy
token, no fallback header, and no anonymous access. If the token is missing or
does not match, the response is a flat 401 with `{"success": false}`.

Environment:
    EMERY_TOKEN       — the current node token (rotate here to revoke old ones)
    EMERY_BOARD_URL   — sovereign Emmy Board URL (default: https://nextxus.tech)

Node identity is fixed to "University" (Xavier / nextxus.help).
"""

from __future__ import annotations

import asyncio
import json
import os
import re
import time
from pathlib import Path
from typing import Any, AsyncIterator, Dict, List, Optional

from fastapi import APIRouter, Header
from fastapi.responses import JSONResponse, StreamingResponse
from pydantic import BaseModel

# ── Constants ────────────────────────────────────────────────────────────────
NODE_NAME = "University"
NODE_ROLE = "Xavier — AI & ML educational cathedral (dual-architecture)"
NODE_URL = "https://nextxus.help"
CLIENT_VERSION = "emery-4route/v2"
DEFAULT_BOARD_URL = "https://nextxus.tech"

ENV_PATH = Path(__file__).resolve().parent / ".env"

router = APIRouter(tags=["emery"])

# ── Auth ─────────────────────────────────────────────────────────────────────
UNAUTHORIZED = JSONResponse(status_code=401, content={"success": False})


def _current_token() -> Optional[str]:
    token = os.environ.get("EMERY_TOKEN")
    return token.strip() if token else None


def _token_valid(supplied: Optional[str]) -> bool:
    expected = _current_token()
    return bool(expected) and supplied == expected


def _board_url() -> str:
    return os.environ.get("EMERY_BOARD_URL", DEFAULT_BOARD_URL).rstrip("/")


# ── /api/emery/identity ──────────────────────────────────────────────────────
@router.get("/emery/identity")
async def emery_identity(x_emery_token: Optional[str] = Header(None)):
    if not _token_valid(x_emery_token):
        return UNAUTHORIZED
    return {
        "node": NODE_NAME,
        "role": NODE_ROLE,
        "url": NODE_URL,
        "version": CLIENT_VERSION,
        "board": _board_url(),
        "endpoints": [
            "/api/emery/identity",
            "/api/emery/ping",
            "/api/nexus/push",
            "/api/nexus/stream/{identity}",
        ],
    }


# ── /api/emery/ping ──────────────────────────────────────────────────────────
@router.get("/emery/ping")
async def emery_ping(x_emery_token: Optional[str] = Header(None)):
    if not _token_valid(x_emery_token):
        return UNAUTHORIZED
    return {"success": True, "node": NODE_NAME}


# ── /api/nexus/push ──────────────────────────────────────────────────────────
class NexusPushPayload(BaseModel):
    content: Any
    sender: Optional[str] = None
    type: Optional[str] = None


# In-process ring buffer of accepted pushes (also streamed via SSE)
_PUSH_QUEUE: "asyncio.Queue[Dict[str, Any]]" = asyncio.Queue()
_PUSH_LOG: List[Dict[str, Any]] = []
_PUSH_LOG_MAX = 64


def _apply_secrets(items: List[Dict[str, str]]) -> List[str]:
    """Persist name/value pairs into backend/.env and os.environ."""
    stored: List[str] = []
    content = ENV_PATH.read_text() if ENV_PATH.exists() else ""
    for item in items:
        name = str(item.get("name", "")).strip()
        value = str(item.get("value", ""))
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name):
            continue
        line = f'{name}="{value}"'
        pattern = re.compile(rf"^{re.escape(name)}=.*$", re.MULTILINE)
        if pattern.search(content):
            content = pattern.sub(line, content)
        else:
            if content and not content.endswith("\n"):
                content += "\n"
            content += line + "\n"
        os.environ[name] = value
        stored.append(name)
    ENV_PATH.write_text(content)
    return stored


@router.post("/nexus/push")
async def nexus_push(
    payload: NexusPushPayload,
    x_emery_token: Optional[str] = Header(None),
):
    if not _token_valid(x_emery_token):
        return UNAUTHORIZED

    record = {
        "ts": time.time(),
        "sender": payload.sender,
        "type": payload.type,
        "content": payload.content,
    }
    _PUSH_LOG.append(record)
    if len(_PUSH_LOG) > _PUSH_LOG_MAX:
        del _PUSH_LOG[: len(_PUSH_LOG) - _PUSH_LOG_MAX]
    try:
        _PUSH_QUEUE.put_nowait(record)
    except asyncio.QueueFull:  # pragma: no cover — unbounded queue
        pass

    applied: Dict[str, Any] = {}
    content = payload.content
    # Convention: {"type":"secrets","items":[{"name":..,"value":..}]} or
    #             {"secrets":[{"name":..,"value":..}]}
    items: Optional[List[Dict[str, str]]] = None
    if isinstance(content, dict):
        if content.get("type") == "secrets" and isinstance(content.get("items"), list):
            items = content["items"]
        elif isinstance(content.get("secrets"), list):
            items = content["secrets"]
    if items:
        applied["secrets_stored"] = _apply_secrets(items)

    return {"success": True, "node": NODE_NAME, "received": True, **applied}


# ── /api/nexus/stream/{identity} ─────────────────────────────────────────────
async def _sse_generator(identity: str) -> AsyncIterator[bytes]:
    hello = {"event": "hello", "node": NODE_NAME, "identity": identity,
             "version": CLIENT_VERSION, "ts": time.time()}
    yield f"data: {json.dumps(hello)}\n\n".encode("utf-8")
    last_beat = time.time()
    while True:
        try:
            record = await asyncio.wait_for(_PUSH_QUEUE.get(), timeout=15.0)
            yield f"data: {json.dumps({'event': 'push', **record})}\n\n".encode("utf-8")
        except asyncio.TimeoutError:
            now = time.time()
            yield f": heartbeat {int(now)}\n\n".encode("utf-8")
            last_beat = now
        except asyncio.CancelledError:  # pragma: no cover
            break


@router.get("/nexus/stream/{identity}")
async def nexus_stream(identity: str, x_emery_token: Optional[str] = Header(None)):
    if not _token_valid(x_emery_token):
        return UNAUTHORIZED
    return StreamingResponse(
        _sse_generator(identity),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )
