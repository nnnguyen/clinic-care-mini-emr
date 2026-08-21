from pydantic import BaseModel
from typing import Optional

class DiagnosisBase(BaseModel):
    code: str
    description: str

class DiagnosisCreate(DiagnosisBase):
    pass

class Diagnosis(DiagnosisBase):
    id: int

    class Config:
        from_attributes = True
