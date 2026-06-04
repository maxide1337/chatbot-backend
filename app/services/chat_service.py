import json
import logging

import boto3 # AWS SDK für Python – wird für den Bedrock-Aufruf benötigt
from botocore.exceptions import BotoCoreError, ClientError  # AWS-spezifische Fehlertypen
from fastapi import HTTPException  # Wird geworfen um strukturierte HTTP-Fehler zurückzugeben
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.chat_model import ChatMessage  # SQLAlchemy-Modell für ChatMessage
logger = logging.getLogger(__name__)


def send_chat(message: str, db: Session) -> ChatMessage:
    response_text = _call_bedrock(message) # Call Bedrock API

    record = ChatMessage(user_message=message, assistant_response=response_text)  # Erstellt ein neues ORM-Objekt mit Frage und Antwort
    db.add(record)     # Fügt das Objekt der aktuellen Datenbank-Session hinzu (noch nicht gespeichert)
    db.commit()        # Schreibt die Änderung dauerhaft in die Datenbank
    db.refresh(record) # Aktualisiert das Objekt mit den Werten aus der Datenbank (z.B. auto-generierte ID)
    return record      # Gibt den gespeicherten Datensatz zurück


def _call_bedrock(message: str) -> str:
    try:
        client = boto3.client("bedrock-runtime", region_name=settings.AWS_REGION)  # Erstellt einen AWS-Bedrock-Client für die konfigurierte Region

        body = json.dumps({                                               # Baut den Request-Body als JSON-String zusammen
            "anthropic_version": "bedrock-2023-05-31",                   # Pflichtfeld: gibt die Anthropic-API-Version an
            "max_tokens": 1024,                                           # Maximale Anzahl an Tokens in der Antwort
            "messages": [{"role": "user", "content": message}],          # Die Nachricht des Nutzers im Chat-Format
        })

        response = client.invoke_model(              # Sendet den Request an das Sprachmodell auf Bedrock
            modelId=settings.BEDROCK_MODEL_ID,       # ID des zu verwendenden Modells (z.B. Claude Haiku)
            body=body,                               # Der JSON-Body mit der Nachricht
            contentType="application/json",          # Format des gesendeten Inhalts
            accept="application/json",               # Format der erwarteten Antwort
        )

        result = json.loads(response["body"].read()) # Liest und parst den Antwort-Body von Bedrock
        return result["content"][0]["text"]          # Extrahiert den Antworttext aus der Bedrock-Antwort

    except (BotoCoreError, ClientError) as e:
        # AWS-Fehler: Bedrock nicht erreichbar, falsche Credentials, Modell nicht verfügbar etc.
        logger.error("Bedrock-Fehler: %s", e)
        raise HTTPException(status_code=503, detail="KI-Service momentan nicht verfügbar")

    except Exception as e:
        # Unerwarteter Fehler: z.B. ungültiges JSON in der Antwort
        logger.error("Unerwarteter Fehler beim Bedrock-Aufruf: %s", e)
        raise HTTPException(status_code=500, detail="Interner Serverfehler")
