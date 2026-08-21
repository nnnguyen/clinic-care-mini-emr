from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import List, Optional
from app.db.session import get_db
from app.models.models import Consultation, Patient, Diagnosis, consultation_diagnosis
from app.schemas.consultation import Consultation as ConsultationSchema, ConsultationCreate, PaginatedResponse
from sqlalchemy import or_, desc, asc

router = APIRouter()

@router.post("/", response_model=ConsultationSchema)
def create_consultation(
    *,
    db: Session = Depends(get_db),
    consultation_in: ConsultationCreate
):
    # 1. Get or create patient
    if consultation_in.patient_id:
        patient = db.query(Patient).filter(Patient.id == consultation_in.patient_id).first()
        if not patient:
            raise HTTPException(status_code=404, detail="Patient not found")
    elif consultation_in.patient_name:
        patient = Patient(name=consultation_in.patient_name)
        db.add(patient)
        db.flush()
    else:
        raise HTTPException(status_code=400, detail="Patient ID or Name is required")

    # 2. Get diagnoses
    diagnoses = []
    if consultation_in.diagnosis_ids:
        diagnoses = db.query(Diagnosis).filter(Diagnosis.id.in_(consultation_in.diagnosis_ids)).all()
        if len(diagnoses) != len(consultation_in.diagnosis_ids):
            raise HTTPException(status_code=400, detail="Some diagnosis IDs are invalid")

    # 3. Create consultation
    consultation = Consultation(
        patient_id=patient.id,
        doctor_id=consultation_in.doctor_id,
        notes=consultation_in.notes,
        diagnoses=diagnoses
    )
    db.add(consultation)
    db.commit()
    db.refresh(consultation)
    return consultation

@router.get("/", response_model=PaginatedResponse[ConsultationSchema])
def list_consultations(
    db: Session = Depends(get_db),
    search: Optional[str] = Query(None, description="Search by patient name or diagnosis code"),
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    sort_by: str = Query("date", description="Sort by 'name', 'code', or 'date'"),
    sort_order: str = Query("desc", description="Sort order 'asc' or 'desc'")
):
    query = db.query(Consultation).join(Patient)
    
    if search:
        search_filter = f"%{search}%"
        # Search by patient name OR diagnosis code
        query = query.filter(
            or_(
                Patient.name.ilike(search_filter),
                Consultation.diagnoses.any(Diagnosis.code.ilike(search_filter))
            )
        )
    
    # Sorting
    order_func = desc if sort_order == "desc" else asc
    
    if sort_by == "name":
        query = query.order_by(order_func(Patient.name))
    elif sort_by == "code":
        # Use a subquery to avoid duplicate consultations due to many-to-many join
        # Sort by the first diagnosis code found for each consultation
        from sqlalchemy import func
        from app.models.models import consultation_diagnosis
        subquery = db.query(
            consultation_diagnosis.c.consultation_id,
            func.min(Diagnosis.code).label("min_code")
        ).join(Diagnosis).group_by(consultation_diagnosis.c.consultation_id).subquery()
        
        query = query.outerjoin(subquery, Consultation.id == subquery.c.consultation_id)
        query = query.order_by(order_func(subquery.c.min_code))
    else: # date
        query = query.order_by(order_func(Consultation.created_at))

    total = query.count()
    pages = (total + size - 1) // size
    items = query.offset((page - 1) * size).limit(size).all()
    
    return {
        "items": items,
        "total": total,
        "page": page,
        "pages": pages,
        "size": size
    }
