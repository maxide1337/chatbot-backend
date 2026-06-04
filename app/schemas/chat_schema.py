from datetime import datetime

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)  # Nachricht darf nicht leer sein und max. 2000 Zeichen haben


class ChatResponse(BaseModel):
    id: int                     # Datenbankid des gespeicherten Eintrags
    message: str                # Die ursprüngliche Nachricht des Nutzers
    response: str               # Die Antwort des Sprachmodells
    created_at: datetime        # Zeitstempel der Erstellung

    model_config = {"from_attributes": True}  # Erlaubt die direkte Umwandlung von SQLAlchemy-Objekten in dieses Schema
