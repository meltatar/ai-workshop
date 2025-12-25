# AI Word Practice — Local Docker Development

This workspace contains a minimal scaffold for an English vocabulary practice app.

Overview:
- Backend: FastAPI (SQLite for development)
- Frontend: React + Vite
- Docker: `docker-compose.dev.yml` for development, `docker-compose.prod.yml` for production

Quick start (development):

1. Ensure Docker is running.
2. Copy or edit `.env` with your values (do not commit secrets).
3. Start dev stack:

```bash
docker compose -f docker-compose.dev.yml up --build
```

This will expose:
- Backend: http://localhost:8000
- Frontend (Vite): http://localhost:5173

Notes:
- Database file: `backend/database.db` (SQLite) — ignore in git.
