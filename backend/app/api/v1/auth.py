"""Auth endpoints."""
import uuid
from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_current_user
from app.core.config import settings
from app.schemas.auth import (
    AuthResponse,
    ForgotPasswordRequest,
    GoogleCallbackRequest,
    LoginRequest,
    LogoutRequest,
    RefreshRequest,
    RegisterRequest,
    ResetPasswordRequest,
    UserOut,
    BusinessOut,
)
from app.services import auth_service, google_oauth_service

router = APIRouter()


@router.post('/register', response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
async def register(payload: RegisterRequest):
    return await auth_service.register_user(payload)


@router.post('/login', response_model=AuthResponse)
async def login(payload: LoginRequest):
    return await auth_service.login_user(payload.email, payload.password)


@router.post('/refresh', response_model=AuthResponse)
async def refresh(payload: RefreshRequest):
    return await auth_service.refresh_tokens(payload.refresh_token)


@router.post('/logout', status_code=status.HTTP_204_NO_CONTENT)
async def logout(payload: LogoutRequest):
    await auth_service.logout(payload.refresh_token)
    return None


@router.get('/me', response_model=AuthResponse)
async def me(current_user: dict = Depends(get_current_user)):
    user, business = await auth_service.get_user_with_business(current_user['id'])
    # Build a fresh response (without rotating tokens) — provide tokens=None alternative is non-trivial,
    # so we just re-issue access for /me convenience.
    from app.core.security import create_access_token, create_refresh_token
    access = create_access_token(user_id=user['id'], business_id=user.get('business_id'))
    # Don't rotate refresh on /me; client already holds one. Return same access for FE convenience.
    user_out = UserOut(
        id=user['id'], email=user['email'], full_name=user.get('full_name'),
        avatar_url=user.get('avatar_url'), business_id=user.get('business_id'),
        role=user.get('role', 'owner'), is_active=user.get('is_active', True),
        is_email_verified=user.get('is_email_verified', False),
        auth_providers=user.get('auth_providers', ['password']),
    )
    business_out = None
    if business:
        business_out = BusinessOut(
            id=business['id'], name=business['name'],
            currency=business.get('currency', 'USD'),
            locale=business.get('locale', 'fr'),
            logo_url=business.get('logo_url'),
        )
    from app.schemas.auth import TokenPair
    return AuthResponse(
        user=user_out,
        business=business_out,
        tokens=TokenPair(
            access_token=access,
            refresh_token='',  # client should keep its existing one
            expires_in=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        ),
    )


@router.post('/forgot-password')
async def forgot_password(payload: ForgotPasswordRequest):
    token = await auth_service.create_password_reset(payload.email)
    # In production: send token by email. V1: return generic response (and token in dev for testing).
    return {
        'message': "Si un compte existe pour cet email, un lien de réinitialisation a été créé.",
        'reset_token_dev': token,  # to remove when SMTP is configured
    }


@router.post('/reset-password')
async def reset_password(payload: ResetPasswordRequest):
    await auth_service.reset_password(payload.token, payload.new_password)
    return {'message': "Mot de passe réinitialisé."}


# ---------- Google OAuth ----------
@router.get('/google/config')
async def google_config():
    return {
        'enabled': settings.google_oauth_enabled,
        'client_id': settings.GOOGLE_CLIENT_ID if settings.google_oauth_enabled else None,
    }


@router.get('/google/authorize-url')
async def google_authorize_url(redirect_uri: str):
    if not settings.google_oauth_enabled:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Google OAuth non configuré",
        )
    state = str(uuid.uuid4())
    url = google_oauth_service.build_authorize_url(redirect_uri, state)
    return {'url': url, 'state': state}


@router.post('/google/callback', response_model=AuthResponse)
async def google_callback(payload: GoogleCallbackRequest):
    return await google_oauth_service.exchange_code_for_user(payload.code, payload.redirect_uri)
