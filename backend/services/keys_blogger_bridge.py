"""
KEYS Federation Blogger Bridge — Scaffold (NOT YET LIVE)
--------------------------------------------------------
Per DIR-056 (Anti-Capture Design) and DIR-062 (Distributed Continuity),
Xavier must eventually mirror its weekly educational blog posts into
the wider Federation via the KEYS node (https://nextxus.org), which
will expose Google APIs (Blogger / Gmail / YouTube / Calendar).

CURRENT STATUS (2026-05-11): KEYS does not yet expose those APIs.
Following DIR-000 (Truth Gate), this module DOES NOT pretend to publish.
It probes KEYS at startup and on demand, and only flips to "live" when
KEYS reports the Blogger endpoint as available.

When KEYS goes live with /api/google/blogger/publish (or equivalent),
update PUBLISH_ENDPOINT below and the publish() function will start
forwarding posts. Until then it returns a clean "awaiting_keys" result.
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from __future__ import annotations

import logging
from typing import Any, Dict, Optional

import httpx

logger = logging.getLogger(__name__)

KEYS_BASE = "https://nextxus.org"
PUBLISH_ENDPOINT = "/api/google/blogger/publish"  # tentative — update when KEYS finalizes
CAPABILITY_ENDPOINT = "/api/federation/capabilities"  # tentative
PROBE_TIMEOUT = 6.0


async def probe_keys_blogger() -> Dict[str, Any]:
    """Return {'available': bool, 'reason': str} — no side effects."""
    url = f"{KEYS_BASE}{CAPABILITY_ENDPOINT}"
    try:
        async with httpx.AsyncClient(timeout=PROBE_TIMEOUT) as client:
            resp = await client.get(url, follow_redirects=True)
        ctype = resp.headers.get("content-type", "").lower()
        if resp.status_code != 200:
            return {"available": False, "reason": f"http_{resp.status_code}"}
        if "json" not in ctype:
            # KEYS still serving HTML landing — not yet wired
            return {"available": False, "reason": "keys_no_json_api_yet"}
        data = resp.json()
        if isinstance(data, dict) and data.get("blogger", {}).get("enabled") is True:
            return {"available": True, "reason": "keys_blogger_online"}
        return {"available": False, "reason": "blogger_capability_not_declared"}
    except Exception as exc:
        return {"available": False, "reason": f"probe_error: {exc}"}


async def publish_to_blogger(
    *,
    title: str,
    body_html: str,
    tags: Optional[list] = None,
    blog_handle: str = "humancodexnextxus",
) -> Dict[str, Any]:
    """
    Forward a Xavier-authored post to KEYS for Blogger publication.
    Returns {'published': bool, 'url': str|None, 'reason': str}.
    """
    probe = await probe_keys_blogger()
    if not probe["available"]:
        return {"published": False, "url": None, "reason": probe["reason"]}

    url = f"{KEYS_BASE}{PUBLISH_ENDPOINT}"
    payload = {
        "blog_handle": blog_handle,
        "title": title,
        "content": body_html,
        "tags": tags or ["Xavier", "NextXus", "Cathedral-Edition-v1.1"],
        "source_node": "scholar",
    }
    try:
        async with httpx.AsyncClient(timeout=15.0) as client:
            resp = await client.post(url, json=payload)
        if resp.status_code in (200, 201):
            data = resp.json()
            return {"published": True, "url": data.get("post_url"), "reason": "ok"}
        return {"published": False, "url": None, "reason": f"http_{resp.status_code}"}
    except Exception as exc:
        return {"published": False, "url": None, "reason": f"publish_error: {exc}"}
