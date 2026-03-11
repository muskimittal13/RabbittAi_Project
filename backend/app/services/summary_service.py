import httpx
from fastapi import HTTPException
from app.core.config import settings


PROMPT_TEMPLATE = """
You are an expert sales analyst.

Based on the following sales dataset summary, generate a professional executive brief.

Requirements:
1. Summarize overall sales performance
2. Mention notable trends or patterns
3. Mention possible risks or anomalies
4. Provide 3 action-oriented recommendations
5. Keep it clear, formal, and under 250 words

DATA:
{context}
"""


async def generate_summary(context: str) -> str:
    if not settings.groq_api_key:
        raise HTTPException(status_code=500, detail="Missing GROQ_API_KEY.")

    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {settings.groq_api_key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {
                "role": "system",
                "content": "You are a concise business intelligence assistant."
            },
            {
                "role": "user",
                "content": PROMPT_TEMPLATE.format(context=context)
            }
        ],
        "temperature": 0.3
    }

    try:
        async with httpx.AsyncClient(timeout=settings.request_timeout_seconds) as client:
            response = await client.post(url, headers=headers, json=payload)
    except Exception:
        raise HTTPException(status_code=502, detail="Failed to connect to LLM provider.")

    if response.status_code >= 400:
        raise HTTPException(status_code=502, detail="LLM generation failed.")

    data = response.json()

    try:
        summary = data["choices"][0]["message"]["content"]
        return summary.strip()
    except Exception:
        raise HTTPException(status_code=502, detail="Invalid response from LLM provider.")