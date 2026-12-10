"""
NextXus University Labs — DeepAI proxy routes.
Keeps DEEPAI_API_KEY server-side; never exposed to the frontend.

Endpoints (all mounted under /api/labs):
    GET  /api/labs/status      → {"configured": bool}
    POST /api/labs/math        → {"text": "..."} → math-solver
    POST /api/labs/text2img    → {"prompt": "..."} → text2img
    POST /api/labs/colorizer   → multipart image → colorizer
    POST /api/labs/humanizer   → {"text": "..."} → ai-humanizer

Failure modes:
    - Missing key → 503 with friendly message.
    - DeepAI error → 502 with generic message; details logged server-side.
"""

import os
import logging
from typing import Optional

import httpx
from fastapi import APIRouter, HTTPException, UploadFile, File, Body
from pydantic import BaseModel

from emergentintegrations.llm.chat import LlmChat, UserMessage
from services.sovereignty import SOVEREIGNTY_PREAMBLE

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/labs", tags=["labs"])

DEEPAI_BASE = "https://api.deepai.org/api"
FRIENDLY_UNAVAILABLE = "Service temporarily unavailable. Please try again shortly."
DEEPAI_TIMEOUT = 60.0

# ── LLM fallback (Emergent LLM Key + Gemini 2.5 Flash) for endpoints
#    DeepAI does not expose as REST — Math solver + AI Humanizer.
LLM_PROVIDER = "gemini"
LLM_MODEL = "gemini-2.5-flash"

MATH_SYSTEM = SOVEREIGNTY_PREAMBLE + """You are the NextXus University Math Tutor.
Solve the problem step-by-step. Show your work clearly. Use LaTeX-style notation only
when it improves clarity. Finish with a boxed final answer on its own line prefixed with
"Answer: ". If the problem is malformed, ask exactly one clarifying question."""

HUMANIZE_SYSTEM = SOVEREIGNTY_PREAMBLE + """You are the NextXus University AI Humanizer.
Rewrite the user's text so it reads as natural, warm, first-person human writing.
Preserve meaning, facts, and structure. Simplify jargon, vary sentence rhythm, remove
robotic hedging, and keep it concise. Return ONLY the humanized text — no preface, no
labels, no meta-commentary."""


def _deepai_key() -> Optional[str]:
    key = os.environ.get("DEEPAI_API_KEY", "").strip()
    return key or None


def _emergent_key() -> Optional[str]:
    key = os.environ.get("EMERGENT_LLM_KEY", "").strip()
    return key or None


class TextPayload(BaseModel):
    text: str


class PromptPayload(BaseModel):
    prompt: str


@router.get("/status")
async def labs_status():
    """Reports whether the DeepAI + LLM keys are configured. Does NOT expose keys."""
    return {
        "configured": _deepai_key() is not None,
        "deepai_configured": _deepai_key() is not None,
        "llm_configured": _emergent_key() is not None,
    }


async def _llm_chat(system_message: str, user_text: str, session_id: str) -> str:
    """One-shot LLM call via Emergent LLM Key + Gemini 2.5 Flash."""
    key = _emergent_key()
    if not key:
        logger.warning(f"EMERGENT_LLM_KEY missing for {session_id}")
        raise HTTPException(status_code=503, detail=FRIENDLY_UNAVAILABLE)
    try:
        chat = LlmChat(
            api_key=key,
            session_id=session_id,
            system_message=system_message,
        ).with_model(LLM_PROVIDER, LLM_MODEL)
        return await chat.send_message(UserMessage(text=user_text))
    except HTTPException:
        raise
    except Exception as e:
        logger.exception(f"LLM failure for {session_id}: {e}")
        raise HTTPException(status_code=502, detail=FRIENDLY_UNAVAILABLE)


async def _post_form(slug: str, data: dict):
    """POST form data to a DeepAI slug endpoint. Returns parsed JSON dict."""
    key = _deepai_key()
    if not key:
        logger.warning(f"DEEPAI_API_KEY missing on /labs/{slug}")
        raise HTTPException(status_code=503, detail=FRIENDLY_UNAVAILABLE)

    try:
        async with httpx.AsyncClient(timeout=DEEPAI_TIMEOUT) as client:
            r = await client.post(
                f"{DEEPAI_BASE}/{slug}",
                headers={"api-key": key},
                data=data,
            )
        if r.status_code != 200:
            logger.error(f"DeepAI {slug} HTTP {r.status_code}: {r.text[:400]}")
            raise HTTPException(status_code=502, detail=FRIENDLY_UNAVAILABLE)
        return r.json()
    except HTTPException:
        raise
    except Exception as e:
        logger.exception(f"DeepAI {slug} failure: {e}")
        raise HTTPException(status_code=502, detail=FRIENDLY_UNAVAILABLE)


async def _post_file(slug: str, image: UploadFile):
    """POST multipart image to a DeepAI slug endpoint. Returns parsed JSON dict."""
    key = _deepai_key()
    if not key:
        logger.warning(f"DEEPAI_API_KEY missing on /labs/{slug}")
        raise HTTPException(status_code=503, detail=FRIENDLY_UNAVAILABLE)

    try:
        content = await image.read()
        if not content:
            raise HTTPException(status_code=400, detail="Empty file upload.")
        files = {
            "image": (
                image.filename or "upload.png",
                content,
                image.content_type or "application/octet-stream",
            )
        }
        async with httpx.AsyncClient(timeout=DEEPAI_TIMEOUT) as client:
            r = await client.post(
                f"{DEEPAI_BASE}/{slug}",
                headers={"api-key": key},
                files=files,
            )
        if r.status_code != 200:
            logger.error(f"DeepAI {slug} HTTP {r.status_code}: {r.text[:400]}")
            raise HTTPException(status_code=502, detail=FRIENDLY_UNAVAILABLE)
        return r.json()
    except HTTPException:
        raise
    except Exception as e:
        logger.exception(f"DeepAI {slug} failure: {e}")
        raise HTTPException(status_code=502, detail=FRIENDLY_UNAVAILABLE)


@router.post("/math")
async def labs_math(payload: TextPayload = Body(...)):
    """Solve a math problem via Emergent LLM Key + Gemini 2.5 Flash.
    (DeepAI does not expose a public math-solver REST endpoint.)"""
    text = (payload.text or "").strip()
    if not text:
        raise HTTPException(status_code=400, detail="Math expression is required.")
    output = await _llm_chat(MATH_SYSTEM, text, session_id="labs-math")
    return {"output": output, "provider": "gemini-2.5-flash"}


@router.post("/text2img")
async def labs_text2img(payload: PromptPayload = Body(...)):
    """Generate an image from text via DeepAI text2img."""
    prompt = (payload.prompt or "").strip()
    if not prompt:
        raise HTTPException(status_code=400, detail="Prompt is required.")
    data = await _post_form("text2img", {"text": prompt})
    return {"output_url": data.get("output_url"), "id": data.get("id")}


@router.post("/colorizer")
async def labs_colorizer(image: UploadFile = File(...)):
    """Colorize a black-and-white photo via DeepAI colorizer."""
    data = await _post_file("colorizer", image)
    return {"output_url": data.get("output_url"), "id": data.get("id")}


@router.post("/humanizer")
async def labs_humanizer(payload: TextPayload = Body(...)):
    """Humanize AI-generated text via Emergent LLM Key + Gemini 2.5 Flash.
    (DeepAI does not expose a public ai-humanizer REST endpoint.)"""
    text = (payload.text or "").strip()
    if not text:
        raise HTTPException(status_code=400, detail="Text is required.")
    output = await _llm_chat(HUMANIZE_SYSTEM, text, session_id="labs-humanizer")
    return {"output": output, "provider": "gemini-2.5-flash"}


# ─── Backwards-compat aliases (kept so any earlier frontend build still works) ───
@router.post("/generate")
async def labs_generate_alias(payload: PromptPayload = Body(...)):
    return await labs_text2img(payload)


@router.post("/colorize")
async def labs_colorize_alias(image: UploadFile = File(...)):
    return await labs_colorizer(image)
