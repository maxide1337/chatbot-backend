from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.endpoints import chat_router, auth_router
from app.core.config import settings
from app.core.logging import setup_logging

setup_logging()  # Logging einmalig beim Start der Anwendung konfigurieren

app = FastAPI(title="ChatBot FastAPI")

# CORS: erlaubt Browser-Frontends den Zugriff auf die API
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],   # Alle HTTP-Methoden erlauben
    allow_headers=["*"],   # Alle Header erlauben
)

app.include_router(chat_router.router, prefix="/api/v1")  # Bindet alle Chat-Endpoints unter dem Pfad /api/v1 ein
app.include_router(auth_router.router, prefix="/api/v1")  # Login-Endpoint unter /api/v1/auth/login


# Health-Check-Endpoint
@app.get("/health")
def health():
    return {"status": "ok"}
