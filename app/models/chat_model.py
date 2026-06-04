from datetime import datetime

from sqlalchemy import DateTime, Integer, String, Text, func  # SQLAlchemy-Spaltentypen und func für Current Timestamp
from sqlalchemy.orm import Mapped, mapped_column # Modernes SQLAlchemy-API für typisierte Spalten

from app.db.session import Base  # Gemeinsame Basisklasse für alle ORM-Modelle


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)       # Primärschlüssel, wird automatisch vergeben
    user_message: Mapped[str] = mapped_column(Text, nullable=False)              # Die Nachricht des Nutzers (darf nicht leer sein)
    assistant_response: Mapped[str] = mapped_column(Text, nullable=False)        # Die Antwort des Sprachmodells (darf nicht leer sein)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())  # Zeitstempel der Erstellung, automatisch von der Datenbank gesetzt
