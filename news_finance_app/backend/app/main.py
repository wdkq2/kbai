from __future__ import annotations

from datetime import datetime
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .core.config import get_allowed_origins
from .routers.news_report import router as news_report_router
from .routers.portfolio import router as portfolio_router

app = FastAPI(title="News & Portfolio API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=get_allowed_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routers
app.include_router(news_report_router)
app.include_router(portfolio_router)

@app.get("/healthz")
async def healthz():
    return {"status": "ok", "time": datetime.utcnow().isoformat()}
