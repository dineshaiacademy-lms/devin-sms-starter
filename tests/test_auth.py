from tests.conftest import TEST_PASSWORD


def test_login_returns_token(client, user):
    resp = client.post("/auth/login", json={"email": user.email, "password": TEST_PASSWORD})
    assert resp.status_code == 200
    assert resp.json()["token_type"] == "bearer"
    assert resp.json()["access_token"]


def test_login_wrong_password_is_rejected(client, user):
    resp = client.post("/auth/login", json={"email": user.email, "password": "wrong"})
    assert resp.status_code == 401


def test_students_require_a_token(client):
    assert client.get("/students").status_code == 401


def test_garbage_token_is_rejected(client):
    resp = client.get("/students", headers={"Authorization": "Bearer not-a-jwt"})
    assert resp.status_code == 401


def test_health_is_public(client):
    assert client.get("/health").json() == {"status": "ok"}
