from __future__ import annotations
from typing import Any, Dict, List

def get_company_news(symbol: str) -> List[Dict[str, Any]]:
    """
    Stub for real News API (e.g., NewsAPI/Finnhub).
    Replace with actual API integration.
    """
    return [
        {"title": f"{symbol} 관련 최신 뉴스 1", "description": f"{symbol}에 대한 첫 번째 기사입니다. (스텁)"},
        {"title": f"{symbol} 관련 최신 뉴스 2", "description": f"{symbol}에 대한 두 번째 기사입니다. (스텁)"},
    ]
