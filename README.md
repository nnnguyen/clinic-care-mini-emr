# ClinicCare Mini EMR

A complete Mini Electronic Medical Record (EMR) system built with Nuxt 3, FastAPI, and PostgreSQL.

## Features
- ICD-10 Diagnosis Search (100+ codes)
- Patient Consultation Management
- Multi-select Diagnosis for Consultations
- Advanced Search by Patient Name or Diagnosis Code
- Dockerized environment
- JWT Authentication (Optional)

## Tech Stack
- **Frontend**: Nuxt 3, TailwindCSS, Pinia
- **Backend**: FastAPI, SQLAlchemy, Pydantic, Alembic
- **Database**: PostgreSQL
- **Containerization**: Docker Compose

## Prerequisites
- Docker and Docker Compose
- Node.js (v20+)
- Python (v3.10+)

## Setup Instructions

### 1. Clone the repository
```bash
git clone <repository-url>
cd clinic-care-mini-emr
```

### 2. Database Setup (Local Postgres)
Ensure you have a PostgreSQL instance running on `localhost:5432`.

1. **Create Database**:
   ```bash
   # Using psql or any database client
   CREATE DATABASE clinic_care;
   ```
2. **Environment Variables**:
   Copy `backend/.env.example` to `backend/.env` and update the `DATABASE_URL`:
   ```env
   DATABASE_URL=postgresql://postgres:postgres@localhost:5432/clinic_care
   ```

### 3. Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run migrations
alembic upgrade head

# Seed data
export PYTHONPATH=$PYTHONPATH:$(pwd)
python app/seed/seed_icd10.py
python app/seed/seed_doctor.py  # Default login: doctor@clinic.com / password123
python app/seed/seed_sample_data.py # Seed patients and consultations

# Start server
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### 4. Frontend Setup
1. **Environment Variables**:
   Copy `frontend/.env.example` to `frontend/.env` and update `NUXT_PUBLIC_API_BASE` if needed:
   ```env
   NUXT_PUBLIC_API_BASE=http://localhost:8000/api/v1
   PORT=3000
   ```

2. **Install and Run**:
   ```bash
   cd frontend
   npm install
   npx nuxt prepare
   npm run dev
   ```

### 5. Running with Docker Compose (Alternative)
```bash
docker-compose up --build

# Run migrations and seed data in the container
docker-compose exec backend alembic upgrade head
docker-compose exec backend python app/seed/seed_icd10.py
docker-compose exec backend python app/seed/seed_doctor.py
docker-compose exec backend python app/seed/seed_sample_data.py
```

### SQLite Fallback (Quick Start)
If you don't want to set up Postgres, you can use SQLite:
1. In `backend/.env` and `backend/alembic.ini`, set the database URL to:
   `sqlite:///./test.db`
2. Run migrations and seeding as described in the Backend Setup section.

## API Documentation
Once the backend is running, you can access the interactive API docs at:
- Swagger UI: `http://localhost:8000/docs`
- Redoc: `http://localhost:8000/redoc`

## Development
### Backend
Refer to the [Backend Setup](#3-backend-setup) section for detailed instructions.

### Frontend
Refer to the [Frontend Setup](#4-frontend-setup) section for detailed instructions.