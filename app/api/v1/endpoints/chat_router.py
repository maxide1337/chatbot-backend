from fastapi import APIRouter, Depends  # API Router und Dependency Injection
from sqlalchemy.orm import Session

from app.core.security import get_current_user  # JWT-Dependency: blockiert unauthentifizierte Requests

from app.db.session import get_db                       # Liefert eine DB Session
from app.schemas.chat_schema import ChatRequest, ChatResponse  # Pydantic-Schemas für Request und Response
from app.services.chat_service import send_chat               # Business-Logik: Bedrock-Aufruf + DB-Speicherung

router = APIRouter()  # Erstellt einen Router, der in main.py eingebunden wird

# ---------------------------------------------------------------------------
# Rate Limiting – Umsetzung mit slowapi
#
# from slowapi import Limiter
# from slowapi.util import get_remote_address
# limiter = Limiter(key_func=get_remote_address)  # Limitierung pro IP-Adresse
#
# Nutzung am Endpoint:
# @limiter.limit("10/minute")  # Maximal 10 Anfragen pro Minute pro IP  
# ---------------------------------------------------------------------------

@router.post("/chat", response_model=ChatResponse) # Endpoint /chat, ChatResponse pydemic Typ der die Antwort validiert
# @limiter.limit("10/minute")
def chat(request: ChatRequest, db: Session = Depends(get_db), current_user=Depends(get_current_user)):  # FastAPI injiziert den Request-Body und die DB-Session automatisch
    record = send_chat(request.message, db)  # Callt Businesslogic
    return ChatResponse(                     # Baut die Antwort aus dem gespeicherten Datenbankdatensatz zusammen
        id=record.id,
        message=record.user_message,
        response=record.assistant_response,
        created_at=record.created_at,
    )
