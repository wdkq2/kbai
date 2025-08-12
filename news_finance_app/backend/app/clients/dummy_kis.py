from __future__ import annotations
import math, random
from typing import Any, Dict

class DummyKISClient:
    async def inquire_daily_price(self, symbol: str, start_yyyymmdd: str, end_yyyymmdd: str) -> Dict[str, Any]:
        # Simple geometric random walk to create close prices
        n = 80
        price = 100.0 + hash(symbol) % 50
        out = []
        for _ in range(n):
            drift, vol = 0.0005, 0.02
            price *= math.exp(drift - 0.5 * vol * vol + vol * random.gauss(0, 1))
            out.append({"stck_clpr": round(price, 2)})
        return {"output2": out}
