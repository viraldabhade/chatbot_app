import os
import httpx
from dotenv import load_dotenv



load_dotenv()


API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
URL = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
SYSTEM_PROMPT = (
 "You are a friendly assistant inside a small demo app. "
 "Keep answers clear and under 150 words unless asked for more."
)



class GeminiError(Exception):
    """Raised when we cannot get a reply from the Gemini API."""


def generate_reply(history: list[dict]) -> str:
    """history = [{"role": "user" | "model", "content": "..."}, ...]"""
    if not API_KEY or API_KEY.startswith("paste_"):
        raise GeminiError("GEMINI_API_KEY is not set in .env")

    body = {
        "systemInstruction": {"parts": [{"text": SYSTEM_PROMPT}]},
        "contents": [
            {"role": m["role"], "parts": [{"text": m["content"]}]} for m in history
        ],
    }

    try:
        resp = httpx.post(
            URL, json=body, headers={"x-goog-api-key": API_KEY}, timeout=30
        )
        resp.raise_for_status()
        return resp.json()["candidates"][0]["content"]["parts"][0]["text"]
    except httpx.HTTPStatusError as e:
        raise GeminiError(
            f"Gemini returned {e.response.status_code}: {e.response.text[:200]}"
        ) from e
    except (httpx.RequestError, KeyError, IndexError) as e:
        raise GeminiError("Could not get a valid reply from Gemini") from e
