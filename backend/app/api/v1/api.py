from fastapi import APIRouter
from app.api.v1.endpoints import diagnosis, consultation, auth

api_router = APIRouter()
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(diagnosis.router, prefix="/diagnosis", tags=["diagnosis"])
api_router.include_router(consultation.router, prefix="/consultations", tags=["consultations"])
