Smart Agriculture Backend Prototype

This is a minimal FastAPI backend that collects sensor data (in-memory) and
provides simple, rule-based farming recommendations.

Run locally:

```bash
pip install -r requirements.txt
uvicorn smart_ag_backend.app.main:app --reload --port 8000
```

Endpoints:

- `POST /sensors` — Ingest sensor reading. Returns stored record with `id` and `timestamp`.
- `GET /sensors` — List recent sensor records (most recent first).
- `GET /recommendation` — Return recommendations based on the latest stored sensor values.

Notes:
- Storage is in-memory (no DB). Data will be lost when the server stops.
- The recommender uses simple threshold rules for demonstration purposes.
