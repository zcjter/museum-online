from datetime import datetime
from typing import Optional

from schemas.base import CamelModel


class UserRegister(CamelModel):
    username: str
    nickname: Optional[str] = None
    password: str


class UserLogin(CamelModel):
    username: str
    password: str


class UserResponse(CamelModel):
    id: int
    username: str
    nickname: Optional[str] = None
    role: str = "USER"
    create_time: Optional[datetime] = None


class TokenResponse(CamelModel):
    access_token: str
    token_type: str = "bearer"
    user: UserResponse


class LoginResponse(CamelModel):
    success: bool
    message: Optional[str] = None
    user: Optional[UserResponse] = None
    access_token: Optional[str] = None
