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

## Project Structure

This project is a monorepo containing both the frontend and backend.

```text
clinic-care-mini-emr/
├── backend/                # FastAPI application
│   ├── app/
│   │   ├── api/            # API endpoints (v1)
│   │   ├── core/           # Security, config, and core logic
│   │   ├── db/             # Database session and base models
│   │   ├── models/         # SQLAlchemy models
│   │   ├── schemas/        # Pydantic schemas (request/response)
│   │   ├── services/       # Business logic layer
│   │   ├── seed/           # Data seeding scripts
│   │   └── tests/          # Pytest suite
│   ├── alembic/            # Database migrations
│   └── Dockerfile          # Backend container definition
├── frontend/               # Nuxt 3 application
│   ├── app/
│   │   ├── components/     # Reusable Vue components
│   │   ├── composables/    # Nuxt composables (API client, etc.)
│   │   ├── layouts/        # Page layouts
│   │   ├── middleware/     # Auth and route middleware
│   │   ├── pages/          # Application routes/pages
│   │   └── stores/         # Pinia state management
│   └── Dockerfile          # Frontend container definition
└── docker-compose.yml      # Orchestration for all services
```

## Project Guidelines

### Development Principles
- **Clean Architecture**: Separation of concerns between API, Services, and Models.
- **Type Safety**: Use Pydantic for backend validation and TypeScript for frontend logic.
- **RESTful API**: Proper use of HTTP methods and status codes.
- **DRY (Don't Repeat Yourself)**: Reusable components and composables in the frontend.

### Backend Guidelines
- Use **SQLAlchemy 2.0+** syntax for database operations.
- All new API endpoints must have corresponding Pydantic schemas.
- Run migrations for any database schema changes: `alembic revision --autogenerate -m "description"`.
- Keep business logic in `services/` and leave route handlers in `api/` lean.

### Frontend Guidelines
- Use **Nuxt 3 Script Setup** (`<script setup lang="ts">`) for all components.
- Use **Tailwind CSS** for styling to maintain consistency.
- Manage global state (like Auth) using **Pinia**.
- Use the `useApi` composable for all backend communication to ensure consistent error handling.

## User Guideline

Welcome to ClinicCare Mini EMR! Here is how to use the application:

### 1. Authentication
- Click on **"Login as Doctor"** in the navigation bar.
- Use the default credentials:
    - **Email**: `doctor@clinic.com`
    - **Password**: `password123`
- Once logged in, you will see a personalized greeting ("Hello, <Name>") in the header.

### 2. Managing Consultations
- **Create New Consultation**: Click **"New Consultation"** on the home page.
    - Enter the patient's name.
    - Search for diagnoses using ICD-10 codes or descriptions (e.g., "A00" or "Cholera").
    - Select one or more diagnoses.
    - Enter clinical notes.
    - Click **"Create Consultation"**.
- **View Past Consultations**: Click **"Consultations"** in the menu or "View Past Consultations" on the home page.
    - You can **Sort** the list by Date, Patient Name, or Diagnosis Code.
    - Navigate through results using the **Pagination** controls (10 items per page).

### 3. Search
- Click **"Search"** in the navigation bar.
- Search by **Patient Name** or **Diagnosis Code**.
- The search results support server-side pagination and provide a quick overview of patient records.

## Development
### Backend
Refer to the [Backend Setup](#3-backend-setup) section for detailed instructions.

### Frontend
Refer to the [Frontend Setup](#4-frontend-setup) section for detailed instructions.