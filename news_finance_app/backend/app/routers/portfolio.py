from __future__ import annotations
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from ..models.portfolio import (
    WeightsRequest, WeightsResponse,
    ScenarioRequest, ScenarioOrderPlan,
)
from ..services.portfolio import calculate_markowitz_weights, calculate_adaptive_plan

router = APIRouter()

@router.post("/api/weights/markowitz", response_model=WeightsResponse)
async def api_markowitz(req: WeightsRequest) -> WeightsResponse:
    return await calculate_markowitz_weights(req)

class AdaptiveRequest(ScenarioRequest):
    current_price: float
    volatility: float

@router.post("/api/scenario/adaptive", response_model=ScenarioOrderPlan)
async def api_adaptive(req: AdaptiveRequest) -> ScenarioOrderPlan:
    if req.current_price <= 0:
        raise HTTPException(status_code=422, detail="current_price must be > 0")
    if not (0 <= req.volatility < 1):
        raise HTTPException(status_code=422, detail="volatility must be in [0,1)")
    return calculate_adaptive_plan(req, current_price=req.current_price, volatility=req.volatility)
