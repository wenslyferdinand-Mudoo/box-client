"""Box Client API - main entry point.

Production-ready FastAPI app with modular structure:
    app/core   - config, security
    app/db     - mongodb connection
    app/models - DB document models
    app/schemas- request/response schemas
    app/services - business logic
    app/api/v1 - HTTP endpoints
"""
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.middleware.cors import CORSMiddleware

from app.api.v1 import api_v1_router
from app.core.config import settings
from app.db.mongodb import close_connection, get_db, init_indexes

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
)
logger = logging.getLogger("boxclient")


@asynccontextmanager
async def lifespan(_app: FastAPI):
    # Startup
    try:
        # touch the db to fail-fast and create indexes
        await get_db().command('ping')
        await init_indexes()
        logger.info("MongoDB connected and indexes ensured.")
    except Exception as e:
        logger.exception("MongoDB init failed: %s", e)
    yield
    # Shutdown
    await close_connection()


app = FastAPI(
    title=f"{settings.APP_NAME} API",
    version="1.0.0",
    description="Production-ready CRM + subscription management API",
    lifespan=lifespan,
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json",
)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=settings.CORS_ORIGINS,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Mount API v1 under /api (Kubernetes ingress routes /api/* to backend)
app.include_router(api_v1_router, prefix="/api/v1")


@app.get("/api/health")
async def health():
    return {"status": "ok", "app": settings.APP_NAME}


@app.get("/api/")
async def root():
    return {
        "app": settings.APP_NAME,
        "version": "1.0.0",
        "docs": "/api/docs",
    }


# Validation error handler -> consistent error format
@app.exception_handler(RequestValidationError)
async def validation_exception_handler(_request: Request, exc: RequestValidationError):
    errors = []
    for err in exc.errors():
        errors.append({
            "field": ".".join(str(x) for x in err.get("loc", [])[1:]),
            "message": err.get("msg", "Validation error"),
            "type": err.get("type", "value_error"),
        })
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={"detail": "Erreur de validation", "errors": errors},
    )
