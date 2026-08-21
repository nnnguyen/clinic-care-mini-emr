import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.db.session import Base, get_db

# Use an in-memory SQLite database for testing
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="module")
def db():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="module")
def client(db):
    def override_get_db():
        try:
            yield db
        finally:
            pass
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c

def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_get_diagnoses_empty(client):
    response = client.get("/api/v1/diagnosis/")
    assert response.status_code == 200
    assert response.json() == []

def test_get_consultations_pagination(client, db):
    # Add some consultations
    from app.models.models import Patient, Consultation
    p = Patient(name="Test Patient Pagination")
    db.add(p)
    db.flush()
    for i in range(15):
        c = Consultation(patient_id=p.id, doctor_id=1, notes=f"Note {i}")
        db.add(c)
    db.commit()

    # Get first page
    response = client.get("/api/v1/consultations/?page=1&size=10")
    assert response.status_code == 200
    data = response.json()
    assert len(data["items"]) == 10
    assert data["total"] >= 15
    assert data["page"] == 1
    assert data["size"] == 10

    # Get second page
    response = client.get("/api/v1/consultations/?page=2&size=10")
    assert response.status_code == 200
    data = response.json()
    assert len(data["items"]) >= 5
    assert data["page"] == 2

def test_get_consultations_sorting(client, db):
    from app.models.models import Patient, Consultation
    db.query(Consultation).delete()
    db.query(Patient).delete()
    
    p1 = Patient(name="Alice")
    p2 = Patient(name="Bob")
    db.add_all([p1, p2])
    db.flush()
    
    c1 = Consultation(patient_id=p1.id, doctor_id=1, notes="Note A")
    c2 = Consultation(patient_id=p2.id, doctor_id=1, notes="Note B")
    db.add_all([c1, c2])
    db.commit()

    # Sort by name asc
    response = client.get("/api/v1/consultations/?sort_by=name&sort_order=asc")
    data = response.json()
    assert data["items"][0]["patient"]["name"] == "Alice"
    assert data["items"][1]["patient"]["name"] == "Bob"

    # Sort by name desc
    response = client.get("/api/v1/consultations/?sort_by=name&sort_order=desc")
    data = response.json()
    assert data["items"][0]["patient"]["name"] == "Bob"
    assert data["items"][1]["patient"]["name"] == "Alice"
