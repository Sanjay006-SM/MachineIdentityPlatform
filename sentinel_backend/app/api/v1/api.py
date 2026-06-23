from fastapi import APIRouter
from app.api.v1.endpoints import health, ingestion, identities, ai

api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(ingestion.router, prefix="/ingestion", tags=["ingestion"])
api_router.include_router(identities.router, prefix="/identities", tags=["identities"])
api_router.include_router(ai.router, prefix="/ai", tags=["ai"])
