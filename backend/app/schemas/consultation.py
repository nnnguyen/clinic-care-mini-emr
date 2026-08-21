from pydantic import BaseModel, EmailStr
from typing import List, Optional, Generic, TypeVar
from datetime import datetime
from app.schemas.diagnosis import Diagnosis

T = TypeVar("T")

class PaginatedResponse(BaseModel, Generic[T]):
    items: List[T]
    total: int
    page: int
    pages: int
    size: int

class PatientBase(BaseModel):
    name: str
    email: Optional[EmailStr] = None
    date_of_birth: Optional[datetime] = None

class PatientCreate(PatientBase):
    pass

class Patient(PatientBase):
    id: int

    class Config:
        from_attributes = True

class ConsultationBase(BaseModel):
    patient_id: Optional[int] = None
    patient_name: Optional[str] = None  # To allow creating patient on the fly or searching
    notes: Optional[str] = None
    diagnosis_ids: List[int] = []

class ConsultationCreate(ConsultationBase):
    doctor_id: int

class Consultation(BaseModel):
    id: int
    patient: Patient
    doctor_id: int
    notes: Optional[str]
    created_at: datetime
    diagnoses: List[Diagnosis] = []

    class Config:
        from_attributes = True
