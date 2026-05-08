from fastapi import APIRouter, Depends

from app.api.deps import get_current_user
from app.schemas.auth import UserOut

router = APIRouter()


@router.get('/me', response_model=UserOut)
async def get_me(current_user: dict = Depends(get_current_user)):
    return UserOut(
        id=current_user['id'],
        email=current_user['email'],
        full_name=current_user.get('full_name'),
        avatar_url=current_user.get('avatar_url'),
        business_id=current_user.get('business_id'),
        role=current_user.get('role', 'owner'),
        is_active=current_user.get('is_active', True),
        is_email_verified=current_user.get('is_email_verified', False),
        auth_providers=current_user.get('auth_providers', ['password']),
    )
