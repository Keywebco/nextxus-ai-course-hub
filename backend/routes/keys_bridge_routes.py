"""
KEYS Federation Bridge — Health/Probe endpoints
-----------------------------------------------
Read-only diagnostics around the KEYS Blogger bridge. Used by the
Architect to see when nextxus.org's Google APIs come online.
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from fastapi import APIRouter

from services.keys_blogger_bridge import probe_keys_blogger

router = APIRouter(prefix="/keys", tags=["keys-bridge"])


@router.get("/blogger/probe")
async def probe_blogger_status():
    """Returns whether KEYS exposes its Google Blogger API yet."""
    probe = await probe_keys_blogger()
    return {
        "node": "keys",
        "url": "https://nextxus.org",
        "blogger_available": probe["available"],
        "reason": probe["reason"],
        "note": "Xavier will auto-publish weekly blogs to Blogger once KEYS reports blogger_available=true.",
    }
