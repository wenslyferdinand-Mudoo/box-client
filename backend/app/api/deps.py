"""Common FastAPI dependencies."""
from fastapi import Depends, Header, HTTPException, status

from app.core.security import decode_token
from app.db.mongodb import get_db


async def get_current_user(authorization: str | None = Header(default=None)) -> dict:
    if not authorization or not authorization.lower().startswith('bearer '):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing bearer token")
    token = authorization.split(' ', 1)[1].strip()
    payload = decode_token(token)
    if payload.get('type') != 'access':
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token type")
    user_id = payload.get('sub')
    if not user_id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token payload")
    db = get_db()
    user = await db.users.find_one({'id': user_id}, {'_id': 0})
    if not user or not user.get('is_active'):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found or inactive")
    return user


async def get_current_business(user: dict = Depends(get_current_user)) -> dict:
    business_id = user.get('business_id')
    if not business_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User has no business yet")
    db = get_db()
    business = await db.businesses.find_one({'id': business_id}, {'_id': 0})
    if not business:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Business not found")
    return business
