from __future__ import annotations
import os

def summarise_text(context: str) -> str:
    """
    Summarize text using OpenAI if OPENAI_API_KEY is set; otherwise return input.
    Uses modern OpenAI Python SDK style.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return context

    try:
        from openai import OpenAI  # type: ignore
        client = OpenAI(api_key=api_key)
        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        resp = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are a concise financial news summarizer."},
                {"role": "user", "content": f"다음 정보를 간결하게 요약해 주세요:\n{context}"},
            ],
            max_tokens=400,
            temperature=0.6,
        )
        content = resp.choices[0].message.content
        return content.strip() if content else context
    except Exception:
        return context
