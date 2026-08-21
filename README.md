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
- Node.js (v18+)
- Python (v3.10+)

## Setup Instructions

### 1. Clone the repository
```bash
git clone <repository-url>
cd clinic-care-mini-emr
```

### 2. Environment Variables
Create `.env` files in the root, `backend`, and `frontend` directories based on the `.env.example` files provided.

### 3. Run with Docker Compose
```bash
docker-compose up --build
```
This will start:
- PostgreSQL: `localhost:5432`
- Backend API: `localhost:8000`
- Frontend App: `localhost:3000`

### 4. Database Migrations and Seeding
After the containers are up, run the following commands to set up the database:

```bash
# Run migrations
docker-compose exec backend alembic upgrade head

# Seed ICD-10 data
docker-compose exec backend python app/seed/seed_icd10.py
```

## API Documentation
Once the backend is running, you can access the interactive API docs at:
- Swagger UI: `http://localhost:8000/docs`
- Redoc: `http://localhost:8000/redoc`

## Development
### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```