from app.db.session import SessionLocal
from app.models.models import Doctor
from app.core.security import get_password_hash

def seed_doctor():
    db = SessionLocal()
    try:
        email = "doctor@clinic.com"
        existing = db.query(Doctor).filter(Doctor.email == email).first()
        if not existing:
            doctor = Doctor(
                name="Dr. Smith",
                email=email,
                hashed_password=get_password_hash("password123")
            )
            db.add(doctor)
            db.commit()
            print(f"Successfully seeded test doctor: {email} / password123")
        else:
            existing.hashed_password = get_password_hash("password123")
            db.commit()
            print(f"Updated password for existing doctor: {email}")
    except Exception as e:
        print(f"Error seeding doctor: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_doctor()
