import httpx
from fastapi import HTTPException
from app.core.config import settings


async def send_summary_email(recipient_email: str, summary: str) -> None:
    if not settings.resend_api_key:
        raise HTTPException(status_code=500, detail="Missing RESEND_API_KEY.")

    url = "https://api.resend.com/emails"
    headers = {
        "Authorization": f"Bearer {settings.resend_api_key}",
        "Content-Type": "application/json"
    }

    html_content = f"""
    <h2>AI Sales Insight Summary</h2>
    <p>{summary.replace(chr(10), "<br>")}</p>
    """

    payload = {
        "from": settings.sender_email,
        "to": [recipient_email],
        "subject": "Sales Insight Executive Summary",
        "html": html_content
    }

    try:
        async with httpx.AsyncClient(timeout=settings.request_timeout_seconds) as client:
            response = await client.post(url, headers=headers, json=payload)
    except Exception:
        raise HTTPException(status_code=502, detail="Failed to connect to email provider.")

    if response.status_code >= 400:
        raise HTTPException(status_code=502, detail="Email delivery failed.")