from app.db.session import SessionLocal
from app.models.models import Doctor
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def seed_doctor():
    db = SessionLocal()
    try:
        email = "doctor@clinic.com"
        existing = db.query(Doctor).filter(Doctor.email == email).first()
        if not existing:
            # Using a simpler hash for seeding if bcrypt has issues or just standard password
            doctor = Doctor(
                name="Dr. Smith",
                email=email,
                hashed_password="hashed_password_placeholder" # Will fix in Step 8
            )
            db.add(doctor)
            db.commit()
            print(f"Successfully seeded test doctor: {email}")
        else:
            print(f"Doctor {email} already exists.")
    except Exception as e:
        print(f"Error seeding doctor: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_doctor()
