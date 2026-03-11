from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.sales import router as sales_router
from app.core.config import settings

app = FastAPI(
    title="Sales Insight Automator API",
    version="1.0.0",
    description="Upload sales CSV/XLSX files, generate AI summaries, and email them."
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in settings.allowed_origins.split(",")],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok"}


app.include_router(sales_router, prefix="/api/v1/sales", tags=["Sales"])