from __future__ import annotations
from typing import List
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from ..services.news_report import generate_news_report

router = APIRouter()

class NewsReportRequest(BaseModel):
    symbols: List[str]

class NewsReportResponse(BaseModel):
    summary: str

@router.post("/api/news_report", response_model=NewsReportResponse)
async def api_news_report(req: NewsReportRequest) -> NewsReportResponse:
    if not req.symbols:
        raise HTTPException(status_code=400, detail="No symbols provided")
    summary = generate_news_report(req.symbols)
    return NewsReportResponse(summary=summary)
