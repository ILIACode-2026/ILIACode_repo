import jwt
import pytest
from fastapi.testclient import TestClient

from ..main import app
from ..storage.memory_manager import database

JWT_SECRET = "test-only-auth-users-jwt-secret-32bytes"


def configure_jwt(monkeypatch, tmp_path):
    monkeypatch.setenv("B6_AUTH_MODE", "jwt")
    monkeypatch.setenv("B6_JWT_SECRET", JWT_SECRET)
    monkeypatch.setenv("B6_DATA_DIR", str(tmp_path))


def login(client, username, password):
    return client.post(
        "/api/login",
        json={"username": username, "password": password},
    )


def test_admin_bootstrap_login(monkeypatch, tmp_path):
    configure_jwt(monkeypatch, tmp_path)
    monkeypatch.setenv("B6_DEMO_PASSWORD_ADMIN", "test-only-admin-password")

    with TestClient(app) as client:
        missing = login(client, "admin", "wrong-password")
        assert missing.status_code == 401

        valid = login(client, "admin", "test-only-admin-password")
        assert valid.status_code == 200
        body = valid.json()
        assert body["username"] == "admin"
        assert body["role"] == "admin"

        payload = jwt.decode(
            body["access_token"], JWT_SECRET, algorithms=["HS256"]
        )
        assert payload["sub"] == "admin"
        assert payload["role"] == "admin"


def test_admin_login_fails_when_admin_password_is_unset(monkeypatch, tmp_path):
    configure_jwt(monkeypatch, tmp_path)
    monkeypatch.delenv("B6_DEMO_PASSWORD_ADMIN", raising=False)

    with TestClient(app) as client:
        assert login(client, "admin", "anything").status_code == 401


@pytest.mark.parametrize("username,password", [("stagiaire", "test-stagiaire"), ("dev", "test-dev")])
def test_non_admin_cannot_create_auth_user(monkeypatch, tmp_path, username, password):
    configure_jwt(monkeypatch, tmp_path)
    monkeypatch.setenv(f"B6_DEMO_PASSWORD_{username.upper()}", password)

    with TestClient(app) as client:
        signed_in = login(client, username, password)
        assert signed_in.status_code == 200
        token = signed_in.json()["access_token"]

        response = client.post(
            "/api/auth/users",
            headers={"Authorization": f"Bearer {token}"},
            json={"username": "created", "password": "password123", "role": "dev"},
        )
        assert response.status_code == 403


def test_auth_user_endpoint_rejects_missing_cookie_only_and_invalid_jwt(monkeypatch, tmp_path):
    configure_jwt(monkeypatch, tmp_path)

    with TestClient(app) as client:
        missing = client.post(
            "/api/auth/users",
            json={"username": "created", "password": "password123", "role": "dev"},
        )
        assert missing.status_code == 401

        client.cookies.set("ilia_user", "a" * 64)
        cookie_only = client.post(
            "/api/auth/users",
            json={"username": "created", "password": "password123", "role": "dev"},
        )
        assert cookie_only.status_code == 401

        invalid = client.post(
            "/api/auth/users",
            headers={"Authorization": "Bearer not-a-valid-token"},
            json={"username": "created", "password": "password123", "role": "dev"},
        )
        assert invalid.status_code == 401


def test_auth_user_endpoint_returns_503_outside_jwt_mode(monkeypatch, tmp_path):
    monkeypatch.setenv("B6_DATA_DIR", str(tmp_path))
    monkeypatch.setenv("B6_AUTH_MODE", "local")
    monkeypatch.setenv("B6_JWT_SECRET", JWT_SECRET)

    with TestClient(app) as client:
        assert client.post(
            "/api/auth/users",
            json={"username": "created", "password": "password123", "role": "dev"},
        ).status_code == 503

    monkeypatch.setenv("B6_AUTH_MODE", "jwt")
    monkeypatch.delenv("B6_JWT_SECRET", raising=False)
    with TestClient(app) as client:
        assert client.post(
            "/api/auth/users",
            json={"username": "created", "password": "password123", "role": "dev"},
        ).status_code == 503


def test_admin_creates_duplicate_and_created_user_logs_in(monkeypatch, tmp_path):
    configure_jwt(monkeypatch, tmp_path)
    monkeypatch.setenv("B6_DEMO_PASSWORD_ADMIN", "test-only-admin-password")

    with TestClient(app) as client:
        admin_login = login(client, "admin", "test-only-admin-password")
        assert admin_login.status_code == 200
        token = admin_login.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}

        created = client.post(
            "/api/auth/users",
            headers=headers,
            json={
                "username": "created-stagiaire",
                "password": "test-created-password",
                "role": "stagiaire",
            },
        )
        assert created.status_code == 201
        assert created.json() == {"username": "created-stagiaire", "role": "stagiaire"}
        assert "password" not in created.text
        assert "password_hash" not in created.text

        duplicate = client.post(
            "/api/auth/users",
            headers=headers,
            json={
                "username": "created-stagiaire",
                "password": "another-password",
                "role": "dev",
            },
        )
        assert duplicate.status_code == 409

        user_login = login(client, "created-stagiaire", "test-created-password")
        assert user_login.status_code == 200
        assert user_login.json()["role"] == "stagiaire"

        wrong_password = login(client, "created-stagiaire", "wrong-password")
        assert wrong_password.status_code == 401

        payload = jwt.decode(
            user_login.json()["access_token"], JWT_SECRET, algorithms=["HS256"]
        )
        assert payload["sub"] == "created-stagiaire"
        assert payload["role"] == "stagiaire"

    with database() as db:
        row = db.execute(
            "SELECT username,password_hash,role,created_by FROM auth_users WHERE username=?",
            ("created-stagiaire",),
        ).fetchone()
        audit_row = db.execute(
            "SELECT detail FROM audit WHERE event='auth_user_created' ORDER BY seq DESC LIMIT 1"
        ).fetchone()

    assert row["username"] == "created-stagiaire"
    assert row["role"] == "stagiaire"
    assert row["created_by"] == "admin"
    assert "$" in row["password_hash"]
    assert "test-created-password" not in row["password_hash"]
    assert "test-created-password" not in audit_row["detail"]
