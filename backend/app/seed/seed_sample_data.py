from app.db.session import SessionLocal
from app.models.models import Patient, Consultation, Doctor, Diagnosis
from datetime import datetime, timedelta
import random

def seed_sample_data():
    db = SessionLocal()
    try:
        # 1. Seed Patients
        patients_data = [
            {"name": "John Doe", "email": "john.doe@example.com", "dob": datetime(1985, 5, 20)},
            {"name": "Jane Smith", "email": "jane.smith@example.com", "dob": datetime(1992, 8, 15)},
            {"name": "Robert Brown", "email": "robert.brown@example.com", "dob": datetime(1970, 12, 10)},
            {"name": "Emily Davis", "email": "emily.davis@example.com", "dob": datetime(2000, 3, 25)},
            {"name": "Michael Wilson", "email": "michael.wilson@example.com", "dob": datetime(1955, 1, 30)},
        ]

        seeded_patients = []
        for p in patients_data:
            existing = db.query(Patient).filter(Patient.email == p["email"]).first()
            if not existing:
                patient = Patient(name=p["name"], email=p["email"], date_of_birth=p["dob"])
                db.add(patient)
                seeded_patients.append(patient)
            else:
                seeded_patients.append(existing)
        
        db.commit()
        print(f"Successfully seeded {len(patients_data)} patients.")

        # 2. Seed Consultations
        doctor = db.query(Doctor).first()
        if not doctor:
            print("No doctor found. Please seed doctor first.")
            return

        diagnoses = db.query(Diagnosis).all()
        if not diagnoses:
            print("No diagnoses found. Please seed ICD-10 data first.")
            return

        for patient in seeded_patients:
            # Check if patient already has consultations
            existing_consultation = db.query(Consultation).filter(Consultation.patient_id == patient.id).first()
            if not existing_consultation:
                # Create 1-2 consultations for each patient
                for i in range(random.randint(1, 2)):
                    consultation = Consultation(
                        patient_id=patient.id,
                        doctor_id=doctor.id,
                        notes=f"Sample consultation notes for {patient.name}. Follow up in {random.randint(1, 4)} weeks.",
                        created_at=datetime.utcnow() - timedelta(days=random.randint(1, 30))
                    )
                    
                    # Add 1-3 random diagnoses
                    sample_diagnoses = random.sample(diagnoses, random.randint(1, 3))
                    consultation.diagnoses = sample_diagnoses
                    
                    db.add(consultation)
        
        db.commit()
        print("Successfully seeded sample consultations.")

    except Exception as e:
        print(f"Error seeding sample data: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_sample_data()
