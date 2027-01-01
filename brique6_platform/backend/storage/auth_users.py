import hashlib
import hmac
import os
import sqlite3

from ..storage.memory_manager import database

PBKDF2_ITERATIONS = 200_000
VALID_ROLES = ("stagiaire", "testeur", "dev", "admin")


def hash_password(password: str) -> str:
    salt = os.urandom(16).hex()
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("ascii"),
        PBKDF2_ITERATIONS,
    ).hex()
    return f"{salt}${digest}"


def verify_password(password: str, password_hash: str) -> bool:
    try:
        salt, expected = password_hash.split("$", 1)
    except (AttributeError, ValueError):
        return False
    supplied = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt.encode("ascii"),
        PBKDF2_ITERATIONS,
    ).hex()
    return hmac.compare_digest(supplied, expected)


def create_auth_user(username: str, password: str, role: str, created_by: str):
    if role not in VALID_ROLES:
        return None
    password_hash = hash_password(password)
    try:
        with database() as db:
            db.execute(
                "INSERT INTO auth_users"
                "(username,password_hash,role,created_by) VALUES(?,?,?,?)",
                (username, password_hash, role, created_by),
            )
    except sqlite3.IntegrityError:
        return False
    return True


def get_auth_user(username: str):
    with database() as db:
        row = db.execute(
            "SELECT username,role FROM auth_users WHERE username=?", (username,)
        ).fetchone()
    if row is None:
        return None
    return {"username": row["username"], "role": row["role"]}


def authenticate_auth_user(username: str, password: str):
    with database() as db:
        row = db.execute(
            "SELECT username,password_hash,role FROM auth_users WHERE username=?",
            (username,),
        ).fetchone()
    if row is None:
        return None
    if not verify_password(password, row["password_hash"]):
        return None
    return {"username": row["username"], "role": row["role"]}
