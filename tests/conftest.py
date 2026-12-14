import os

# Tests use their own signing key; set before the app is imported.
os.environ["JWT_SECRET"] = "test-only-signing-key-0123456789abcdef"

import pytest  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402
from sqlalchemy import create_engine  # noqa: E402
from sqlalchemy.orm import sessionmaker  # noqa: E402
from sqlalchemy.pool import StaticPool  # noqa: E402

from app.auth import hash_password  # noqa: E402
from app.db import Base, get_db  # noqa: E402
from app.main import app  # noqa: E402
from app.models import User  # noqa: E402

TEST_PASSWORD = "Passw0rd!"


@pytest.fixture()
def db_session():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)
    TestingSession = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)
    session = TestingSession()
    try:
        yield session
    finally:
        session.close()
        engine.dispose()


@pytest.fixture()
def client(db_session):
    app.dependency_overrides[get_db] = lambda: db_session
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


@pytest.fixture()
def user(db_session):
    u = User(email="teacher@school.test", full_name="Test Teacher",
             password_hash=hash_password(TEST_PASSWORD))
    db_session.add(u)
    db_session.commit()
    return u


@pytest.fixture()
def auth_headers(client, user):
    resp = client.post("/auth/login", json={"email": user.email, "password": TEST_PASSWORD})
    assert resp.status_code == 200
    return {"Authorization": f"Bearer {resp.json()['access_token']}"}


@pytest.fixture()
def student_payload():
    return {
        "first_name": "Diya",
        "last_name": "Iyer",
        "email": "diya.iyer@school.test",
        "grade": 7,
        "classes_attended": 45,
        "classes_total": 50,
    }
