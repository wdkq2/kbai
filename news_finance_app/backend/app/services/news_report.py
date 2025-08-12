from __future__ import annotations
from typing import Any, Dict, List

from .news import get_company_news
from .finance import get_financial_metrics
from .summarizer import summarise_text

def generate_news_report(symbols: List[str]) -> str:
    lines: List[str] = []
    for symbol in symbols:
        for item in get_company_news(symbol):
            lines.append(f"[뉴스] {item.get('title')}: {item.get('description')}")
        metrics = get_financial_metrics(symbol)
        metrics_str = ", ".join([f"{k} {v}" for k, v in metrics.items()])
        lines.append(f"[재무] {symbol}: {metrics_str}")
    return summarise_text("\n".join(lines))
