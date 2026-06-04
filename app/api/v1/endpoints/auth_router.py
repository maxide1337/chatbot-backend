from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import create_access_token, verify_password  # JWT erstellen und Passwort prüfen
from app.db.session import get_db
from app.models.user_model import User
from app.schemas.user_schema import LoginRequest, TokenResponse

router = APIRouter()


@router.post("/auth/login", response_model=TokenResponse)  # Login-Endpoint: gibt JWT zurück
def login(request: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == request.username).first()  # User aus DB laden
    if not user or not verify_password(request.password, user.hashed_password):  # Credentials prüfen
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Ungültige Zugangsdaten",
            headers={"WWW-Authenticate": "Bearer"},
        )
    token = create_access_token({"sub": user.username})  # JWT mit Username als Subject ausstellen
    return TokenResponse(access_token=token)
