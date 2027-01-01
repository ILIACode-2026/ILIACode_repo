import hashlib
import hmac
import os

from fastapi import HTTPException

DEMO_ROLES = ("admin", "dev", "testeur", "stagiaire")
PASSWORD_ENV = {
    "admin": "B6_DEMO_PASSWORD_ADMIN",
    "dev": "B6_DEMO_PASSWORD_DEV",
    "testeur": "B6_DEMO_PASSWORD_TESTEUR",
    "stagiaire": "B6_DEMO_PASSWORD_STAGIAIRE",
}


def server_account(username: str):
    # Résout d'abord les comptes demo configurés côté serveur.
    if username in DEMO_ROLES:
        if username != "admin":
            return {"username": username, "role": username}
        if os.getenv(PASSWORD_ENV[username], "").strip():
            return {"username": username, "role": username}

    # Repli vers les comptes provisionnés en SQLite.
    from ..storage.auth_users import get_auth_user

    return get_auth_user(username)


def _hash_password(password: str, salt: str) -> str:
    # PBKDF2-SHA256 derives an in-memory password hash; secrets stay outside Git.
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("utf-8"),
        200_000,
    ).hex()


def authenticate_demo(username: str, password: str):
    if username not in DEMO_ROLES:
        return None

    environment_name = PASSWORD_ENV[username]
    configured_password = os.getenv(environment_name)
    if not configured_password:
        if username == "admin":
            return None
        raise HTTPException(503, "Demo account is not configured")

    expected_hash = _hash_password(configured_password, f"iliacode-demo-{username}")
    supplied_hash = _hash_password(password, f"iliacode-demo-{username}")

    if not hmac.compare_digest(supplied_hash, expected_hash):
        raise HTTPException(401, "Invalid username or password")

    return {"username": username, "role": username}
