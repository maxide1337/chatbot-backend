import pytest
from fastapi.testclient import TestClient  # Simuliert HTTP-Requests ohne echten Server

from app.main import app

client = TestClient(app)  # TestClient wrapped die FastAPI-App für Tests


def test_health():
    # Prüft ob der Health-Check-Endpoint erreichbar ist und "ok" zurückgibt
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_chat_empty_message_rejected(authenticated_client):
    # Leere Nachricht muss von Pydantic abgelehnt werden (min_length=1)
    # Auth wird per Fixture umgangen damit Pydantic-Validierung greift
    response = authenticated_client.post("/api/v1/chat", json={"message": ""})
    assert response.status_code == 422  # Unprocessable Entity – Validierungsfehler


def test_chat_requires_auth():
    # Chat-Endpoint darf ohne gültigen JWT nicht erreichbar sein
    response = client.post("/api/v1/chat", json={"message": "Hallo"})
    assert response.status_code == 401  # Unauthorized


def test_login_invalid_credentials(client):
    # Login mit falschen Zugangsdaten muss 401 zurückgeben
    response = client.post("/api/v1/auth/login", json={"username": "nobody", "password": "wrong"})
    assert response.status_code == 401
