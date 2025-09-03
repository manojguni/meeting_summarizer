# AI-Powered Meeting Summarizer

AI-powered system to upload meeting transcripts and generate concise summaries using background jobs. Built with FastAPI, Celery, PostgreSQL, Redis, and React TypeScript.

## Features
- JWT authentication (register, login)
- Upload meeting transcripts or raw text
- Background summarization via Celery and OpenAI API
- Status tracking and real-time polling
- RESTful API with FastAPI docs
- Dockerized stack (PostgreSQL, Redis, backend, worker, frontend)
- Unit and integration tests (pytest)

## Tech Stack
- Backend: FastAPI, SQLAlchemy, Celery, Redis, PostgreSQL
- Frontend: React + TypeScript + Vite
- Auth: JWT (HS256)
- AI: OpenAI API (configurable)
- Containerization: Docker, docker-compose

## Getting Started

### Prerequisites
- Docker and Docker Compose installed
- OpenAI API key (or adjust `tasks.py` to use a mock summarizer)

### Setup
1. Copy environment template and edit values:
   ```bash
   cp .env.example .env
   ```
2. Build and start all services:
   ```bash
   docker compose up --build
   ```
3. Open the frontend at `http://localhost:5173` and API docs at `http://localhost:8000/docs`.

### Local Development (without Docker)
- Backend:
  ```bash
  cd backend
  python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
  pip install -r requirements.txt
  uvicorn app.main:app --reload --port 8000
  ```
- Worker:
  ```bash
  cd backend
  celery -A app.celery_worker.celery_app worker --loglevel=INFO
  ```
- Frontend:
  ```bash
  cd frontend
  npm install
  npm run dev
  ```

### Testing
```bash
cd backend
pytest -q
```

### Environment Variables
See `.env.example` for all variables.

### Security Notes
- Use a strong `SECRET_KEY` in production.
- Configure CORS as needed.
- Rotate API keys regularly.

### API Overview
- `POST /auth/register`, `POST /auth/login`
- `GET /meetings` (list), `POST /meetings` (create + queue summarization)
- `GET /meetings/{id}` (details), includes summary when ready

## License
MIT
