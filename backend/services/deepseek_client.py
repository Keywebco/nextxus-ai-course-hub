"""
DeepSeek client — OpenAI-compatible wrapper for deepseek-chat.
Base URL: https://api.deepseek.com/v1
Model:    deepseek-chat

Reads DEEPSEEK_API_KEY from environment. If the key is missing or empty,
`is_configured()` returns False and callers must fall back to their default
provider (Emergent LLM Key / Gemini 2.5 Flash).

Sovereignty preamble is prepended automatically for consistency with
intelligent_chat / blog_writer / course_tutors.
"""

import os
import logging
from typing import List, Dict, Optional

from openai import AsyncOpenAI
from dotenv import load_dotenv

from services.sovereignty import SOVEREIGNTY_PREAMBLE

load_dotenv()

logger = logging.getLogger(__name__)

DEEPSEEK_BASE_URL = "https://api.deepseek.com/v1"
DEEPSEEK_MODEL = "deepseek-chat"


def is_configured() -> bool:
    """True iff DEEPSEEK_API_KEY is present and non-empty."""
    key = os.getenv("DEEPSEEK_API_KEY", "").strip()
    return bool(key)


def _client() -> AsyncOpenAI:
    key = os.getenv("DEEPSEEK_API_KEY", "").strip()
    if not key:
        raise RuntimeError(
            "DEEPSEEK_API_KEY not configured. Add it to /app/backend/.env "
            "and restart the backend before invoking DeepSeek."
        )
    return AsyncOpenAI(api_key=key, base_url=DEEPSEEK_BASE_URL)


async def chat_completion(
    system_message: str,
    user_message: str,
    history: Optional[List[Dict]] = None,
    temperature: float = 0.7,
    max_tokens: int = 2048,
) -> str:
    """
    Non-streaming chat completion against DeepSeek.
    system_message is auto-prepended with SOVEREIGNTY_PREAMBLE if not already present.
    history is a list of {"role": "user"|"assistant", "content": "..."} dicts (optional).
    Returns the assistant's reply text.
    """
    if not system_message.startswith("[EchoCore64"):
        system_message = SOVEREIGNTY_PREAMBLE + system_message

    messages: List[Dict] = [{"role": "system", "content": system_message}]
    if history:
        messages.extend(history)
    messages.append({"role": "user", "content": user_message})

    client = _client()
    resp = await client.chat.completions.create(
        model=DEEPSEEK_MODEL,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
    )
    return resp.choices[0].message.content or ""
