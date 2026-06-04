import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.db.session import Base, get_db
from app.core.security import get_current_user

TEST_DATABASE_URL = "sqlite:///./test.db"  # Separate Test-Datenbank, wird nach den Tests gelöscht

engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="session", autouse=True)
def setup_test_db():
    Base.metadata.create_all(bind=engine)  # Tabellen vor den Tests anlegen
    yield
    Base.metadata.drop_all(bind=engine)    # Tabellen nach den Tests wieder entfernen


@pytest.fixture()
def db_session(setup_test_db):
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.rollback()  # Änderungen nach jedem Test zurückrollen damit Tests isoliert bleiben
        db.close()


@pytest.fixture()
def client(db_session):
    def override_get_db():  # Ersetzt die echte DB-Dependency durch die Test-DB
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


@pytest.fixture()
def authenticated_client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            pass

    class FakeUser:  # Simuliert einen eingeloggten User ohne echten JWT
        id = 1
        username = "testuser"

    app.dependency_overrides[get_db] = override_get_db
    app.dependency_overrides[get_current_user] = lambda: FakeUser()  # Auth-Dependency überschreiben
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
