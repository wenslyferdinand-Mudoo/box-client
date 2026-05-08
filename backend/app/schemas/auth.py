"""Auth request/response schemas."""
from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    full_name: str = Field(min_length=1, max_length=120)
    business_name: Optional[str] = Field(default=None, max_length=120)


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class RefreshRequest(BaseModel):
    refresh_token: str


class LogoutRequest(BaseModel):
    refresh_token: Optional[str] = None


class ForgotPasswordRequest(BaseModel):
    email: EmailStr


class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str = Field(min_length=8, max_length=128)


class GoogleCallbackRequest(BaseModel):
    code: str
    redirect_uri: str  # frontend tells us which redirect was used


class UserOut(BaseModel):
    id: str
    email: EmailStr
    full_name: Optional[str]
    avatar_url: Optional[str]
    business_id: Optional[str]
    role: str
    is_active: bool
    is_email_verified: bool
    auth_providers: list[str]


class BusinessOut(BaseModel):
    id: str
    name: str
    currency: str
    locale: str
    logo_url: Optional[str]


class TokenPair(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = 'bearer'
    expires_in: int  # seconds for access token


class AuthResponse(BaseModel):
    user: UserOut
    business: Optional[BusinessOut] = None
    tokens: TokenPair
