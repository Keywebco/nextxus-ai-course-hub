"""
Federation Content Distribution Query
Checks all Federation apps for podcast distribution status
"""
# Xavier (successor to Scholar, recycled per DIR-084 — Informed Consent)


from fastapi import APIRouter, HTTPException
import httpx
import logging
from typing import Dict, List

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/federation/content", tags=["federation-content"])

FEDERATION_APPS = {
    "keys": {
        "name": "KEYS (The Library)",
        "url": "https://nextxus.org",
        "check_endpoint": "/api/federation/index"
    },
    "geminus": {
        "name": "Geminus (The Architect)",
        "url": "https://nextxus.digital",
        "check_endpoint": "/api/federation/heartbeat"
    },
    "scholar": {
        "name": "Xavier (The Teacher)",
        "url": "https://nextxus.help",
        "check_endpoint": "/api/federation/heartbeat"
    }
}


@router.get("/podcast-distribution")
async def check_podcast_distribution():
    """
    Query all Federation apps to see where Father's podcasts are being distributed
    
    Returns status of podcast integration across the Federation
    """
    results = {
        "query": "Where are Father's podcasts going?",
        "podcast_source": {
            "platform": "YouTube",
            "playlist_id": "PLM9vg3bOgbD_usmDSsm0zdskROI7FpgOR",
            "title": "NextXus Federation Podcasts"
        },
        "distribution_status": {},
        "recommendations": []
    }
    
    async with httpx.AsyncClient(timeout=10.0) as client:
        for app_key, app_info in FEDERATION_APPS.items():
            try:
                response = await client.get(
                    f"{app_info['url']}{app_info['check_endpoint']}",
                    follow_redirects=True
                )
                
                if response.status_code == 200:
                    # Truth Gate (DIR-000): some Federation nodes return HTML (e.g. nextxus.org
                    # serves a landing page), not JSON. Treat non-JSON as 'online but no API yet'
                    # rather than crashing the whole endpoint with JSONDecodeError.
                    content_type = response.headers.get("content-type", "").lower()
                    raw_text = response.text or ""
                    parsed_data = None
                    if "json" in content_type:
                        try:
                            parsed_data = response.json()
                        except ValueError:
                            parsed_data = None

                    if parsed_data is not None:
                        results["distribution_status"][app_key] = {
                            "app_name": app_info["name"],
                            "status": "online",
                            "has_content_api": "content" in str(parsed_data).lower() or "blog" in str(parsed_data).lower(),
                            "response": parsed_data
                        }
                    else:
                        # HTML / non-JSON response — node is alive but doesn't expose JSON yet
                        sniff = raw_text.lower()
                        results["distribution_status"][app_key] = {
                            "app_name": app_info["name"],
                            "status": "online_no_api",
                            "has_content_api": "content" in sniff or "blog" in sniff or "podcast" in sniff,
                            "note": "Node responded with non-JSON content (likely HTML landing page).",
                            "content_type": content_type or "unknown"
                        }
                else:
                    results["distribution_status"][app_key] = {
                        "app_name": app_info["name"],
                        "status": "offline",
                        "error": f"HTTP {response.status_code}"
                    }
                    
            except Exception as e:
                results["distribution_status"][app_key] = {
                    "app_name": app_info["name"],
                    "status": "error",
                    "error": str(e)
                }
    
    # Xavier (this app) status
    results["distribution_status"]["scholar"]["current_integration"] = {
        "blogs": {
            "humancodex_nextxus": "https://humancodexnextxus.blogspot.com/",
            "ecom_whazup_today": "https://ecomwhazuptoday.blogspot.com/",
            "integrated": True,
            "display": "Embedded in Resources section"
        },
        "podcasts": {
            "youtube_playlist": "PLM9vg3bOgbD_usmDSsm0zdskROI7FpgOR",
            "integrated": True,
            "display": "Embedded video player in Resources section"
        }
    }
    
    # Add recommendations
    results["recommendations"] = [
        "Xavier: ✅ Blogs and podcasts embedded in Resources section",
        "KEYS: Check if Google APIs (Blogger, YouTube) are ready for auto-posting",
        "Geminus: Could display podcast feed on command center",
        "Future: Auto-sync new podcast episodes across all Federation apps"
    ]
    
    return results


@router.get("/blogger-status")
async def check_blogger_integration():
    """Check status of Blogger API integration across Federation"""
    return {
        "primary_blog": "https://humancodexnextxus.blogspot.com/",
        "secondary_blog": "https://ecomwhazuptoday.blogspot.com/",
        "scholar_integration": "✅ Both blogs embedded in Resources section",
        "blogger_api_status": "Waiting for KEYS to complete Google API integration",
        "next_steps": [
            "KEYS will enable Blogger API for auto-posting",
            "Xavier will post course announcements to HumanCodex blog",
            "Gmail API will enable student communications",
            "Calendar API will manage course schedules",
            "YouTube API will auto-update podcast embeds"
        ]
    }
