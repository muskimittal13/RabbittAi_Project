from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from email_validator import validate_email, EmailNotValidError

from app.services.file_parser import parse_sales_file
from app.services.summary_service import generate_summary
from app.services.email_service import send_summary_email
from app.core.config import settings

router = APIRouter()


@router.post("/summary-email")
async def summary_email(
    recipient_email: str = Form(...),
    file: UploadFile = File(...)
):
    try:
        valid = validate_email(recipient_email)
        recipient_email = valid.email
    except EmailNotValidError:
        raise HTTPException(status_code=400, detail="Invalid recipient email.")

    parsed_context = await parse_sales_file(file, settings.max_file_size_mb)
    summary = await generate_summary(parsed_context)
    await send_summary_email(recipient_email, summary)

    return {
        "message": "Summary generated and emailed successfully.",
        "recipient": recipient_email,
        "summary_preview": summary[:500]
    }

