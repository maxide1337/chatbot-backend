from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)  # Eindeutiger Benutzername
    hashed_password: Mapped[str] = mapped_column(String(200), nullable=False)  # Passwort wird nie im Klartext gespeichert
