from sqlalchemy import create_engine                      # Erstellt die Datenbankverbindung
from sqlalchemy.orm import DeclarativeBase, sessionmaker  # Basisklasse für ORM-Modelle und Factory für DB-Sessions

from app.core.config import settings  # Config Object

engine = create_engine(
    settings.DATABASE_URL,                     # DB URL
    connect_args={"check_same_thread": False}, # Nur für SQLite: erlaubt Zugriff aus mehreren Threads
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)  # Factory für DB-Sessions; Änderungen werden erst bei commit() gespeichert


class Base(DeclarativeBase):  # Basisklasse, von der alle ORM-Modelle erben müssen
    pass


def get_db():           # FastAPI-Dependency: stellt eine DB-Session pro Request bereit und schließt sie danach
    db = SessionLocal() # Öffnet eine neue Datenbank-Session
    try:
        yield db        # Gibt die Session an den Endpoint weiter (Dependency Injection)
    finally:
        db.close()      # Schließt die Session nach dem Request – auch bei Fehlern
