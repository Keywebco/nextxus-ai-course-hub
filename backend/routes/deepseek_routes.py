"""
DeepSeek status route — /api/deepseek/status
Read-only endpoint: reports whether DEEPSEEK_API_KEY is configured.
Does NOT expose the key value. Safe for public consumption / smoke tests.
"""

from fastapi import APIRouter
from services.deepseek_client import is_configured, DEEPSEEK_BASE_URL, DEEPSEEK_MODEL

router = APIRouter(prefix="/deepseek", tags=["deepseek"])


@router.get("/status")
async def deepseek_status():
    return {
        "configured": is_configured(),
        "base_url": DEEPSEEK_BASE_URL,
        "model": DEEPSEEK_MODEL,
    }
