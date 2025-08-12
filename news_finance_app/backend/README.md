# Backend (FastAPI)

## Quickstart
```bash
cd backend
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export OPENAI_API_KEY=sk-...                # optional for summarization
export OPENAI_MODEL=gpt-4o-mini             # optional
export ALLOW_ORIGINS=http://localhost:3000  # optional
uvicorn app.main:app --reload
```

## Endpoints
- `POST /api/news_report` → { symbols: string[] } → { summary: string }
- `POST /api/weights/markowitz` → 마코위츠 가중치 계산
- `POST /api/scenario/adaptive` → 변동성 기반 주문 플랜

소스 구조는 `app/` 아래에 `routers/`, `services/`, `models/`, `clients/`, `core/` 로 나뉘어 있습니다.
실서비스에서는 `services/news.py`, `services/finance.py`, `clients/dummy_kis.py` 를 실제 API로 교체하세요.
