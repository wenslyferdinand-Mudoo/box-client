"""MongoDB connection & helpers."""
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase

from app.core.config import settings

_client: AsyncIOMotorClient | None = None
_db: AsyncIOMotorDatabase | None = None


def get_client() -> AsyncIOMotorClient:
    global _client
    if _client is None:
        _client = AsyncIOMotorClient(settings.MONGO_URL)
    return _client


def get_db() -> AsyncIOMotorDatabase:
    global _db
    if _db is None:
        _db = get_client()[settings.DB_NAME]
    return _db


async def init_indexes() -> None:
    """Create indexes for collections (idempotent)."""
    db = get_db()
    # users
    await db.users.create_index('email', unique=True)
    await db.users.create_index('id', unique=True)
    await db.users.create_index('google_id', sparse=True)
    # businesses
    await db.businesses.create_index('id', unique=True)
    await db.businesses.create_index('owner_user_id')
    # refresh_tokens
    await db.refresh_tokens.create_index('jti', unique=True)
    await db.refresh_tokens.create_index('user_id')
    await db.refresh_tokens.create_index('expires_at', expireAfterSeconds=0)
    # password resets
    await db.password_resets.create_index('token', unique=True)
    await db.password_resets.create_index('expires_at', expireAfterSeconds=0)


async def close_connection() -> None:
    global _client, _db
    if _client is not None:
        _client.close()
        _client = None
        _db = None
