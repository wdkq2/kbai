from __future__ import annotations
from typing import Any, Dict, List, Tuple
from datetime import datetime, timedelta
import math

import numpy as np

from ..clients.dummy_kis import DummyKISClient
from ..models.portfolio import (
    WeightsRequest, WeightsResponse, WeightResult,
    ScenarioRequest, ScenarioOrderPlan, ScenarioOrderItem,
)
from ..utils.async_tools import gather_safe

async def _fetch_price_series(client, symbol: str, n_days: int = 60) -> List[float]:
    end_date = datetime.now().strftime("%Y%m%d")
    start_date = (datetime.now() - timedelta(days=n_days * 2)).strftime("%Y%m%d")
    data: Dict[str, Any] = await client.inquire_daily_price(symbol, start_date, end_date)
    prices: List[float] = []
    for entry in reversed(data.get("output2", [])):
        try:
            close = float(entry.get("stck_clpr", 0))
        except Exception:
            continue
        if close > 0:
            prices.append(close)
        if len(prices) >= n_days:
            break
    return list(reversed(prices))

async def calculate_markowitz_weights(req: WeightsRequest, client=None) -> WeightsResponse:
    if not req.items:
        return WeightsResponse(results=[])

    if client is None:
        client = DummyKISClient()

    symbols = [it.symbol for it in req.items]
    tasks = [_fetch_price_series(client, s) for s in symbols]
    price_lists: List[List[float]] = await gather_safe(tasks)

    min_len = min((len(lst) for lst in price_lists), default=0)
    if min_len < 2:
        n = max(len(symbols), 1)
        equal = 1.0 / n
        results: List[WeightResult] = []
        for sym, prices in zip(symbols, price_lists):
            price = prices[-1] if prices else 0.0
            initial_cash = req.total_cash * equal * req.initial_buy_ratio
            dca_cash = req.total_cash * equal * (1 - req.initial_buy_ratio)
            limit_price = price * (1 - req.discount_rate) if price else 0
            results.append(WeightResult(
                symbol=sym,
                weight=round(equal, 4),
                initial_buy_cash=round(initial_cash, 2),
                dca_cash=round(dca_cash, 2),
                limit_price_hint=round(limit_price, 2),
            ))
        return WeightsResponse(results=results)

    return_arrays: List[np.ndarray] = []
    latest_prices: List[float] = []
    for prices in price_lists:
        prices = prices[-min_len:]
        arr = np.array(prices, dtype=float)
        latest_prices.append(float(arr[-1]))
        daily_ret = arr[1:] / arr[:-1] - 1.0
        return_arrays.append(daily_ret)

    R = np.vstack(return_arrays)  # (assets, observations)
    mu = R.mean(axis=1)
    Sigma = np.cov(R)
    try:
        Sigma_inv = np.linalg.pinv(Sigma)
        raw = Sigma_inv @ mu
    except Exception:
        raw = np.ones(len(symbols))
    w = raw / raw.sum()
    w = np.clip(w, 0.10, 0.40)
    w = w / w.sum()

    results: List[WeightResult] = []
    for sym, wi, price in zip(symbols, w, latest_prices):
        initial_cash = req.total_cash * float(wi) * req.initial_buy_ratio
        dca_cash = req.total_cash * float(wi) * (1 - req.initial_buy_ratio)
        limit_price = price * (1 - req.discount_rate) if price else 0
        results.append(WeightResult(
            symbol=sym,
            weight=round(float(wi), 4),
            initial_buy_cash=round(float(initial_cash), 2),
            dca_cash=round(float(dca_cash), 2),
            limit_price_hint=round(float(limit_price), 2),
        ))
    return WeightsResponse(results=results)

def calculate_adaptive_plan(req: ScenarioRequest, current_price: float, volatility: float) -> ScenarioOrderPlan:
    if volatility < 0.02:
        structure: List[Tuple[float, float | None]] = [(0.60, None), (0.40, -0.03)]
    elif volatility < 0.04:
        structure = [(0.50, None), (0.30, -0.03), (0.20, -0.06)]
    else:
        structure = [(0.40, None), (0.30, -0.05), (0.30, -0.08)]

    orders: List[ScenarioOrderItem] = []
    for ratio, offset in structure:
        cash = req.total_cash * ratio
        if offset is None:
            price_for_qty = current_price
            limit_price = 0.0
            order_type = "market"
        else:
            limit_price = round(current_price * (1 + offset), 2)
            price_for_qty = limit_price
            order_type = "limit"
        qty = math.floor(cash / price_for_qty) if price_for_qty > 0 else 0
        orders.append(ScenarioOrderItem(order_type=order_type, qty=qty, price=limit_price, ratio=ratio))

    return ScenarioOrderPlan(
        symbol=req.symbol,
        scenario=req.scenario,
        total_cash=req.total_cash,
        price=round(current_price, 2),
        reason=req.reason,
        orders=orders,
    )
