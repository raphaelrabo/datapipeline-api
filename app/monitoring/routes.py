from fastapi import APIRouter, Depends
from app.monitoring.health import get_health
from app.auth.routes import get_current_user

router = APIRouter()


@router.get("/health")
async def health_check():
    """Public health check endpoint."""
    return {"status": "healthy"}


@router.get("/metrics")
async def metrics(current_user: dict = Depends(get_current_user)):
    """Detailed system and pipeline metrics (auth required)."""
    return get_health()
