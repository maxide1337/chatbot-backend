from datetime import datetime, timedelta, timezone

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext
from sqlalchemy.orm import Session

from app.core.config import settings
from app.db.session import get_db

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")  # Passwort-Hashing mit bcrypt
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")  # tokenUrl verweist auf den Login-Endpoint der den JWT ausstellt


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)  # Plaintext-Passwort gegen gespeicherten Hash prüfen


def hash_password(password: str) -> str:
    return pwd_context.hash(password)  # Passwort hashen vor dem Speichern in der DB


def create_access_token(data: dict) -> str:
    payload = data.copy()
    payload["exp"] = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)  # Ablaufzeit setzen
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=ALGORITHM)  # Token mit SECRET_KEY signieren


def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Token ungültig oder abgelaufen",
        headers={"WWW-Authenticate": "Bearer"},  # Standard-Header für Bearer-Auth
    )
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[ALGORITHM])  # Token entschlüsseln
        username: str = payload.get("sub")  # "sub" (Subject) enthält den Usernamen
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    from app.models.user_model import User  # Import hier um zirkuläre Imports zu vermeiden
    user = db.query(User).filter(User.username == username).first()  # User aus DB laden
    if user is None:
        raise credentials_exception
    return user
