from __future__ import annotations
import os

def get_allowed_origins() -> list[str]:
    raw = os.getenv("ALLOW_ORIGINS", "http://localhost:3000")
    return [o.strip() for o in raw.split(",") if o.strip()]
