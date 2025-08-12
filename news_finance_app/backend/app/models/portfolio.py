from __future__ import annotations
from enum import Enum
from pydantic import BaseModel
from typing import List

class ScenarioType(str, Enum):
    basic = "basic"
    confident = "confident"
    chase = "chase"
    conservative = "conservative"
    adaptive = "adaptive"

class PortfolioItem(BaseModel):
    symbol: str
    reason: str

class WeightsRequest(BaseModel):
    total_cash: float
    items: List[PortfolioItem]
    initial_buy_ratio: float = 0.5
    discount_rate: float = 0.03

class WeightResult(BaseModel):
    symbol: str
    weight: float
    initial_buy_cash: float
    dca_cash: float
    limit_price_hint: float

class WeightsResponse(BaseModel):
    results: List[WeightResult]

class ScenarioRequest(BaseModel):
    symbol: str
    total_cash: float
    scenario: ScenarioType
    reason: str

class ScenarioOrderItem(BaseModel):
    order_type: str  # "market" | "limit"
    qty: int
    price: float     # 0 for market
    ratio: float

class ScenarioOrderPlan(BaseModel):
    symbol: str
    scenario: ScenarioType
    total_cash: float
    price: float
    reason: str
    orders: List[ScenarioOrderItem]
