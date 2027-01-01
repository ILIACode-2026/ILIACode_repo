import os
from typing import Annotated, Literal

from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel, Field, StringConstraints

from ..security.jwt_auth import verify_access_token
from ..storage.audit import log
from ..storage.auth_users import create_auth_user

router = APIRouter(prefix="/api")

Username = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True,
        min_length=1,
        max_length=64,
        pattern=r"^[A-Za-z0-9_.-]+$",
    ),
]
Password = Annotated[str, Field(min_length=8, max_length=512)]
AuthRole = Literal["stagiaire", "testeur", "dev", "admin"]


class AuthUserRequest(BaseModel):
    username: Username
    password: Password
    role: AuthRole


@router.post("/auth/users", status_code=201)
def add_auth_user(body: AuthUserRequest, request: Request):
    if os.getenv("B6_AUTH_MODE", "local") != "jwt":
        raise HTTPException(503, "JWT authentication is disabled")
    if not os.getenv("B6_JWT_SECRET", "").strip():
        raise HTTPException(503, "JWT secret is not configured")

    account = verify_access_token(request)
    if account["role"] != "admin":
        raise HTTPException(403, "Only an admin can create users")

    created = create_auth_user(
        body.username,
        body.password,
        body.role,
        account["username"],
    )
    if created is False:
        raise HTTPException(409, "A user with this username already exists")

    log(
        account["username"],
        "admin",
        "auth_user_created",
        {"username": body.username, "role": body.role},
    )
    return {"username": body.username, "role": body.role}
