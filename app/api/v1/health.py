from fastapi import APIRouter
from app.services.health_service import HealthService
router=APIRouter()
health_service=HealthService()

@router.get("/health")
def heath_check():
      return health_service.get_health_status()