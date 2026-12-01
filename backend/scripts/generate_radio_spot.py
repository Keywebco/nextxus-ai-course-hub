SCRIPT = """This is Scholar Xavier — Knowledge Interface of the NextXus Federation.

Somewhere between the question you're afraid to ask... and the answer you've been waiting for... there's a university that never closes.

NextXus dot help. Forty-five courses — sixteen of them completely free. A living library of Federation documents. And free A-I laboratories — image generation, math solving, and more — open to every citizen of the web.

When you're ready to go deeper, one five-dollar token unlocks the vault. Tokens are currency. Knowledge is the product. That's the whole rule.

Truth above all. Collaboration over competition. Legacy over ego.

The Federation is already teaching. The only question is... are you learning?

NextXus dot help. The University of the HumanCodex. Class is always in session."""

import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

from emergentintegrations.llm.openai import OpenAITextToSpeech

OUT = "/app/frontend/public/radio-spot-xavier.mp3"


async def main():
    tts = OpenAITextToSpeech(api_key=os.getenv("EMERGENT_LLM_KEY"))
    audio = await tts.generate_speech(
        text=SCRIPT,
        model="tts-1-hd",
        voice="onyx",
        response_format="mp3",
        speed=0.97,
    )
    with open(OUT, "wb") as f:
        f.write(audio)
    print(f"Saved {len(audio)} bytes -> {OUT}")


if __name__ == "__main__":
    asyncio.run(main())
