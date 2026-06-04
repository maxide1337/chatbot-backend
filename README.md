# ChatBot Backend

A FastAPI backend for an AI chatbot powered by AWS Bedrock (Claude). Features JWT authentication, SQLAlchemy ORM, Alembic migrations, Docker support, and a GitHub Actions CI pipeline.

## Tech Stack

| Layer | Technology |
|---|---|
| Framework | FastAPI |
| AI | AWS Bedrock (Claude claude-3-haiku) |
| Database | SQLAlchemy + Alembic (SQLite dev / PostgreSQL prod) |
| Auth | JWT via python-jose + bcrypt |
| Validation | Pydantic v2 |
| Container | Docker + docker-compose |
| CI | GitHub Actions |
| Package Manager | uv |

## Project Structure

```
app/
├── main.py              # Entry point, CORS, health check
├── core/
│   ├── config.py        # Settings from .env (pydantic-settings)
│   ├── logging.py       # Logging setup
│   └── security.py      # JWT creation & validation
├── api/v1/endpoints/
│   ├── chat_router.py   # POST /api/v1/chat
│   └── auth_router.py   # POST /api/v1/auth/login
├── models/
│   ├── chat_model.py    # ChatMessage ORM model
│   └── user_model.py    # User ORM model
├── schemas/
│   ├── chat_schema.py   # Pydantic request/response schemas
│   └── user_schema.py   # Login & token schemas
├── services/
│   └── chat_service.py  # Business logic: Bedrock call + DB save
└── db/
    └── session.py       # Connection pool & session dependency
alembic/                 # Database migrations
tests/                   # pytest tests
```

## Setup

**1. Install dependencies**
```bash
uv sync
```

**2. Configure environment**
```bash
cp .env.example .env
# Edit .env with your values
```

**3. Run database migrations**
```bash
uv run alembic upgrade head
```

**4. Start the server**
```bash
uv run uvicorn app.main:app --reload
```

Swagger UI available at `http://localhost:8000/docs`

## Environment Variables

See `.env.example` for all required variables:

```
DATABASE_URL=sqlite:///./chat.db
AWS_REGION=us-east-1
BEDROCK_MODEL_ID=anthropic.claude-3-haiku-20240307-v1:0
ALLOWED_ORIGINS=["http://localhost:3000"]
SECRET_KEY=your-secret-key
```

AWS credentials are picked up automatically via environment variables or an IAM Role — no hardcoded keys.

## API Endpoints

| Method | Path | Description | Auth |
|---|---|---|---|
| GET | `/health` | Health check | No |
| POST | `/api/v1/auth/login` | Login, returns JWT | No |
| POST | `/api/v1/chat` | Send message to AI | JWT required |

## Running Tests

```bash
uv run pytest tests/ -v
```

## Docker

```bash
docker-compose up --build
```
