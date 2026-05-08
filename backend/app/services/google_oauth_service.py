"""Google OAuth service. REMINDER: DO NOT HARDCODE THE URL, OR ADD ANY FALLBACKS OR REDIRECT URLS, THIS BREAKS THE AUTH"""
import uuid
from datetime import datetime, timezone
from typing import Optional
from urllib.parse import urlencode

import httpx
from fastapi import HTTPException, status

from app.core.config import settings
from app.db.mongodb import get_db
from app.models.user import BusinessDoc, UserDoc
from app.schemas.auth import AuthResponse
from app.services.auth_service import _build_auth_response

GOOGLE_AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
GOOGLE_TOKEN_URL = "https://oauth2.googleapis.com/token"
GOOGLE_USERINFO_URL = "https://www.googleapis.com/oauth2/v3/userinfo"


def _utcnow_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def build_authorize_url(redirect_uri: str, state: str) -> str:
    if not settings.google_oauth_enabled:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Google OAuth non configuré",
        )
    params = {
        'client_id': settings.GOOGLE_CLIENT_ID,
        'redirect_uri': redirect_uri,
        'response_type': 'code',
        'scope': 'openid email profile',
        'state': state,
        'access_type': 'offline',
        'prompt': 'select_account',
    }
    return f"{GOOGLE_AUTH_URL}?{urlencode(params)}"


async def exchange_code_for_user(code: str, redirect_uri: str) -> AuthResponse:
    if not settings.google_oauth_enabled:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Google OAuth non configuré",
        )
    async with httpx.AsyncClient(timeout=15.0) as client:
        token_resp = await client.post(
            GOOGLE_TOKEN_URL,
            data={
                'code': code,
                'client_id': settings.GOOGLE_CLIENT_ID,
                'client_secret': settings.GOOGLE_CLIENT_SECRET,
                'redirect_uri': redirect_uri,
                'grant_type': 'authorization_code',
            },
            headers={'Content-Type': 'application/x-www-form-urlencoded'},
        )
        if token_resp.status_code != 200:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Google token exchange failed: {token_resp.text}",
            )
        access_token = token_resp.json().get('access_token')
        if not access_token:
            raise HTTPException(status_code=400, detail="No access_token from Google")

        userinfo_resp = await client.get(
            GOOGLE_USERINFO_URL,
            headers={'Authorization': f'Bearer {access_token}'},
        )
        if userinfo_resp.status_code != 200:
            raise HTTPException(status_code=400, detail="Failed to fetch Google userinfo")
        info = userinfo_resp.json()

    google_id = info.get('sub')
    email = (info.get('email') or '').lower().strip()
    full_name = info.get('name')
    picture = info.get('picture')
    if not email or not google_id:
        raise HTTPException(status_code=400, detail="Invalid Google profile")

    db = get_db()
    user = await db.users.find_one(
        {'$or': [{'google_id': google_id}, {'email': email}]}, {'_id': 0}
    )
    if user is None:
        # create new user + business
        user_id = str(uuid.uuid4())
        business = BusinessDoc(
            name=f"{full_name or email}'s Workspace", owner_user_id=user_id
        ).model_dump()
        await db.businesses.insert_one(business)
        user_doc = UserDoc(
            id=user_id,
            email=email,
            full_name=full_name,
            google_id=google_id,
            avatar_url=picture,
            business_id=business['id'],
            role='owner',
            is_active=True,
            is_email_verified=True,
            auth_providers=['google'],
        ).model_dump()
        await db.users.insert_one(user_doc)
        user = user_doc
    else:
        # link google to existing account
        update = {
            'google_id': google_id,
            'avatar_url': picture or user.get('avatar_url'),
            'is_email_verified': True,
            'updated_at': _utcnow_iso(),
            'last_login_at': _utcnow_iso(),
        }
        providers = list(set(user.get('auth_providers', []) + ['google']))
        update['auth_providers'] = providers
        if not user.get('business_id'):
            business = BusinessDoc(
                name=f"{full_name or email}'s Workspace", owner_user_id=user['id']
            ).model_dump()
            await db.businesses.insert_one(business)
            update['business_id'] = business['id']
        await db.users.update_one({'id': user['id']}, {'$set': update})
        user = await db.users.find_one({'id': user['id']}, {'_id': 0})

    business = None
    if user.get('business_id'):
        business = await db.businesses.find_one({'id': user['business_id']}, {'_id': 0})
    return await _build_auth_response(user, business)
