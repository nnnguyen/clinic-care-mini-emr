from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app.db.session import get_db
from app.models.models import Diagnosis
from app.schemas.diagnosis import Diagnosis as DiagnosisSchema

router = APIRouter()

@router.get("/", response_model=List[DiagnosisSchema])
def get_diagnoses(
    db: Session = Depends(get_db),
    search: Optional[str] = Query(None, description="Search by diagnosis code or description"),
    limit: int = 100
):
    query = db.query(Diagnosis)
    if search:
        search_filter = f"%{search}%"
        query = query.filter(
            (Diagnosis.code.ilike(search_filter)) | 
            (Diagnosis.description.ilike(search_filter))
        )
    return query.limit(limit).all()
