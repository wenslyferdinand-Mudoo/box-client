"""Authentication business logic."""
import uuid
from datetime import datetime, timezone
from typing import Optional

from fastapi import HTTPException, status

from app.core.config import settings
from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    hash_password,
    verify_password,
)
from app.db.mongodb import get_db
from app.models.user import BusinessDoc, RefreshTokenDoc, UserDoc
from app.schemas.auth import (
    AuthResponse,
    BusinessOut,
    RegisterRequest,
    TokenPair,
    UserOut,
)


def _utcnow_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


async def _build_auth_response(user: dict, business: Optional[dict]) -> AuthResponse:
    access = create_access_token(user_id=user['id'], business_id=user.get('business_id'))
    refresh, jti, expires_at = create_refresh_token(
        user_id=user['id'], business_id=user.get('business_id')
    )
    db = get_db()
    rt_doc = RefreshTokenDoc(
        jti=jti,
        user_id=user['id'],
        business_id=user.get('business_id'),
        expires_at=expires_at,
    ).model_dump()
    # store as UTC datetime for TTL index to work
    rt_doc['expires_at'] = expires_at
    await db.refresh_tokens.insert_one(rt_doc)

    business_out = (
        BusinessOut(
            id=business['id'],
            name=business['name'],
            currency=business.get('currency', 'USD'),
            locale=business.get('locale', 'fr'),
            logo_url=business.get('logo_url'),
        )
        if business
        else None
    )
    return AuthResponse(
        user=UserOut(
            id=user['id'],
            email=user['email'],
            full_name=user.get('full_name'),
            avatar_url=user.get('avatar_url'),
            business_id=user.get('business_id'),
            role=user.get('role', 'owner'),
            is_active=user.get('is_active', True),
            is_email_verified=user.get('is_email_verified', False),
            auth_providers=user.get('auth_providers', ['password']),
        ),
        business=business_out,
        tokens=TokenPair(
            access_token=access,
            refresh_token=refresh,
            expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        ),
    )


async def register_user(payload: RegisterRequest) -> AuthResponse:
    db = get_db()
    email = payload.email.lower().strip()
    existing = await db.users.find_one({'email': email})
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="Un compte existe déjà avec cet email"
        )

    # Create business first
    user_id = str(uuid.uuid4())
    biz_name = payload.business_name or f"{payload.full_name}'s Workspace"
    business = BusinessDoc(name=biz_name, owner_user_id=user_id, currency='USD').model_dump()
    await db.businesses.insert_one(business)

    user_doc = UserDoc(
        id=user_id,
        email=email,
        full_name=payload.full_name,
        hashed_password=hash_password(payload.password),
        business_id=business['id'],
        role='owner',
        is_active=True,
        auth_providers=['password'],
    ).model_dump()
    await db.users.insert_one(user_doc)

    # update last_login
    await db.users.update_one(
        {'id': user_id}, {'$set': {'last_login_at': _utcnow_iso()}}
    )
    user_doc['last_login_at'] = _utcnow_iso()

    return await _build_auth_response(user_doc, business)


async def login_user(email: str, password: str) -> AuthResponse:
    db = get_db()
    email = email.lower().strip()
    user = await db.users.find_one({'email': email}, {'_id': 0})
    if not user or not user.get('hashed_password'):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Identifiants invalides"
        )
    if not user.get('is_active'):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Compte désactivé"
        )
    if not verify_password(password, user['hashed_password']):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Identifiants invalides"
        )

    business = None
    if user.get('business_id'):
        business = await db.businesses.find_one({'id': user['business_id']}, {'_id': 0})

    await db.users.update_one(
        {'id': user['id']}, {'$set': {'last_login_at': _utcnow_iso()}}
    )
    return await _build_auth_response(user, business)


async def refresh_tokens(refresh_token: str) -> AuthResponse:
    payload = decode_token(refresh_token)
    if payload.get('type') != 'refresh':
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token"
        )
    db = get_db()
    jti = payload.get('jti')
    user_id = payload.get('sub')
    if not jti or not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid refresh token"
        )
    stored = await db.refresh_tokens.find_one({'jti': jti}, {'_id': 0})
    if not stored or stored.get('revoked'):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token revoked or unknown",
        )
    user = await db.users.find_one({'id': user_id}, {'_id': 0})
    if not user or not user.get('is_active'):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found or inactive"
        )

    # rotate: revoke old, issue new
    await db.refresh_tokens.update_one({'jti': jti}, {'$set': {'revoked': True}})

    business = None
    if user.get('business_id'):
        business = await db.businesses.find_one({'id': user['business_id']}, {'_id': 0})
    return await _build_auth_response(user, business)


async def logout(refresh_token: Optional[str]) -> None:
    if not refresh_token:
        return
    try:
        payload = decode_token(refresh_token)
    except HTTPException:
        return
    jti = payload.get('jti')
    if not jti:
        return
    db = get_db()
    await db.refresh_tokens.update_one({'jti': jti}, {'$set': {'revoked': True}})


async def get_user_with_business(user_id: str) -> tuple[dict, Optional[dict]]:
    db = get_db()
    user = await db.users.find_one({'id': user_id}, {'_id': 0})
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    business = None
    if user.get('business_id'):
        business = await db.businesses.find_one({'id': user['business_id']}, {'_id': 0})
    return user, business


async def create_password_reset(email: str) -> Optional[str]:
    """Generates a reset token; returns it (V1: returned to client; in prod, email it)."""
    db = get_db()
    email = email.lower().strip()
    user = await db.users.find_one({'email': email}, {'_id': 0})
    if not user:
        # do not reveal
        return None
    from datetime import timedelta
    token = str(uuid.uuid4()) + str(uuid.uuid4()).replace('-', '')
    expires_at = datetime.now(timezone.utc) + timedelta(hours=1)
    await db.password_resets.insert_one(
        {
            'token': token,
            'user_id': user['id'],
            'expires_at': expires_at,
            'used': False,
            'created_at': _utcnow_iso(),
        }
    )
    return token


async def reset_password(token: str, new_password: str) -> None:
    db = get_db()
    rec = await db.password_resets.find_one({'token': token})
    if not rec or rec.get('used'):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Lien invalide ou expiré"
        )
    expires_at = rec.get('expires_at')
    if isinstance(expires_at, datetime) and expires_at.tzinfo is None:
        expires_at = expires_at.replace(tzinfo=timezone.utc)
    if expires_at and expires_at < datetime.now(timezone.utc):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Lien expiré"
        )
    hashed = hash_password(new_password)
    await db.users.update_one(
        {'id': rec['user_id']},
        {'$set': {'hashed_password': hashed, 'updated_at': _utcnow_iso()}},
    )
    await db.password_resets.update_one({'token': token}, {'$set': {'used': True}})
    # revoke all refresh tokens for the user
    await db.refresh_tokens.update_many({'user_id': rec['user_id']}, {'$set': {'revoked': True}})
