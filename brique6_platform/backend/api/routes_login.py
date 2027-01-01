import os

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from ..security.demo_accounts import authenticate_demo
from ..security.jwt_auth import create_access_token
from ..storage.auth_users import authenticate_auth_user

router = APIRouter(prefix="/api")


class LoginRequest(BaseModel):
    username: str = Field(min_length=1, max_length=64)
    password: str = Field(min_length=1, max_length=512)


@router.post("/login")
def login(body: LoginRequest):
    if os.getenv("B6_AUTH_MODE", "local") != "jwt":
        raise HTTPException(503, "JWT login is disabled")
    if not os.getenv("B6_JWT_SECRET", "").strip():
        raise HTTPException(503, "JWT secret is not configured")

    username = body.username.strip()
    account = authenticate_demo(username, body.password)
    if account is None:
        account = authenticate_auth_user(username, body.password)
    if account is None:
        raise HTTPException(401, "Invalid username or password")

    token = create_access_token(account["username"], account["role"])
    return {
        "access_token": token,
        "token_type": "bearer",
        "username": account["username"],
        "role": account["role"],
    }
