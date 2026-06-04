from pydantic import BaseModel


class LoginRequest(BaseModel):
    username: str  # Benutzername aus dem Login-Formular
    password: str  # Passwort im Klartext – wird nur hier kurz gehalten, nie gespeichert


class TokenResponse(BaseModel):
    access_token: str   # Der ausgestellte JWT
    token_type: str = "bearer"  # Standard-Typ für OAuth2 Bearer Tokens
