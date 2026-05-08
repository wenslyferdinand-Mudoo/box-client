"""User & Business pydantic models (DB schema-aware)."""
import uuid
from datetime import datetime, timezone
from typing import Optional, List

from pydantic import BaseModel, ConfigDict, EmailStr, Field


def _utcnow_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


class BusinessDoc(BaseModel):
    model_config = ConfigDict(extra='ignore')

    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str
    owner_user_id: str
    currency: str = 'USD'
    timezone: str = 'UTC'
    locale: str = 'fr'
    logo_url: Optional[str] = None
    tax_rate: float = 0.0
    created_at: str = Field(default_factory=_utcnow_iso)
    updated_at: str = Field(default_factory=_utcnow_iso)


class UserDoc(BaseModel):
    model_config = ConfigDict(extra='ignore')

    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    email: EmailStr
    full_name: Optional[str] = None
    hashed_password: Optional[str] = None  # null if google-only
    google_id: Optional[str] = None
    avatar_url: Optional[str] = None
    business_id: Optional[str] = None
    role: str = 'owner'  # owner|admin|member
    is_active: bool = True
    is_email_verified: bool = False
    auth_providers: List[str] = Field(default_factory=lambda: ['password'])
    created_at: str = Field(default_factory=_utcnow_iso)
    updated_at: str = Field(default_factory=_utcnow_iso)
    last_login_at: Optional[str] = None


class RefreshTokenDoc(BaseModel):
    model_config = ConfigDict(extra='ignore')

    jti: str
    user_id: str
    business_id: Optional[str] = None
    expires_at: datetime
    created_at: str = Field(default_factory=_utcnow_iso)
    revoked: bool = False
    user_agent: Optional[str] = None
    ip: Optional[str] = None
