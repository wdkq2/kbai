from __future__ import annotations
from typing import Any, List
import asyncio

async def gather_safe(tasks: List[Any]) -> List[Any]:
    if not tasks:
        return []
    return await asyncio.gather(*tasks)
