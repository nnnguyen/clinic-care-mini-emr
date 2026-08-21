from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import List, Optional
from app.db.session import get_db
from app.models.models import Consultation, Patient, Diagnosis, consultation_diagnosis
from app.schemas.consultation import Consultation as ConsultationSchema, ConsultationCreate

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

@router.get("/", response_model=List[ConsultationSchema])
def list_consultations(
    db: Session = Depends(get_db),
    search: Optional[str] = Query(None, description="Search by patient name or diagnosis code"),
    skip: int = 0,
    limit: int = 100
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
    
    return query.order_by(Consultation.created_at.desc()).offset(skip).limit(limit).all()
