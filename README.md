# Mini Consultation Management System

A full-stack application for managing patients, consultations, and AI-powered consultation summaries built with Django REST Framework and React.

## Features

- Patient CRUD (create, list)
- Consultation CRUD (create, list) with filtering by patient
- AI-powered consultation summary generation (OpenAI or mock fallback)
- Token-based authentication (register + login)
- Swagger/OpenAPI documentation
- Pagination on all list endpoints
- React frontend with Bootstrap UI
- Unit tests with full coverage of models, serializers, and API endpoints

## Tech Stack

**Backend:**
- Python 3.10+
- Django 4.2
- Django REST Framework
- django-filter, django-cors-headers
- drf-spectacular (Swagger docs)
- OpenAI Python SDK

**Frontend:**
- React 19 (Vite)
- React Router
- Axios
- React Bootstrap

## Project Structure

```
Docspert/
├── config/              # Django project settings, root URL conf
├── apps/
│   ├── user/            # User registration & token auth
│   ├── patient/         # Patient model & API
│   └── consultation/    # Consultation model, API & AI service
├── frontend/            # React + Vite frontend
│   ├── src/
│   │   ├── api/         # Axios client
│   │   ├── components/  # Reusable UI components
│   │   ├── context/     # Auth context provider
│   │   └── pages/       # Route pages
│   ├── Dockerfile
│   └── vite.config.js
├── manage.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── entrypoint.sh
├── .env.example
└── README.md
```

## Setup Instructions

### Option A: Docker (recommended)

```bash
git clone <repository-url>
cd Docspert
cp .env.example .env
# Edit .env and set your SECRET_KEY and optionally OPENAI_API_KEY

docker compose up --build
```

- Backend API: `http://localhost:8000/api/`
- Frontend: `http://localhost:5173/`
- Swagger docs: `http://localhost:8000/api/docs/`

Migrations run automatically on backend startup.

### Option B: Local development

#### Backend

```bash
git clone <repository-url>
cd Docspert
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env and set your SECRET_KEY and optionally OPENAI_API_KEY
python3 manage.py migrate
python3 manage.py runserver
```

The API will be available at `http://localhost:8000/api/`.

#### Frontend

In a separate terminal:

```bash
cd frontend
npm install
npm run dev
```

The frontend will be available at `http://localhost:5173/`.

The Vite dev server proxies `/api` requests to the Django backend at `http://localhost:8000`, so both must be running simultaneously.

## API Endpoints

| Method | Endpoint                                      | Description               |
| ------ | --------------------------------------------- | ------------------------- |
| POST   | `/api/patients/`                               | Create a new patient      |
| GET    | `/api/patients/`                               | List all patients         |
| POST   | `/api/consultations/`                          | Create a new consultation |
| GET    | `/api/consultations/`                          | List all consultations    |
| GET    | `/api/consultations/?patient={id}`             | Filter by patient         |
| POST   | `/api/consultations/{id}/generate-summary/`    | Generate AI summary       |
| POST   | `/api/users/`                                  | Register a new user       |
| POST   | `/api/auth/login/`                             | Login (get auth token)    |

All patient and consultation endpoints require authentication (`Authorization: Token <token>` header).

## API Documentation (Swagger)

Visit `http://localhost:8000/api/docs/` for interactive Swagger UI documentation.

## Running Tests

```bash
python3 manage.py test apps --verbosity=2
```

## Frontend Usage

1. **Register** a new account at `/register`
2. **Login** at `/login` to receive an auth token (stored automatically)
3. **Patients page** (`/patients`): view patient list and create new patients
4. **Consultations page** (`/consultations`): view consultations (filterable by patient), create new ones, and click any row to open the detail modal
5. **Generate AI Summary**: in the consultation detail modal, click "Generate AI Summary" to produce and display the summary

## AI Summary Integration

The system supports two modes for generating consultation summaries:

1. **OpenAI mode**: When `OPENAI_API_KEY` is set in `.env`, the system calls the OpenAI API (gpt-3.5-turbo) to generate a structured medical summary.
2. **Mock mode**: When `OPENAI_API_KEY` is empty or not set, a structured mock summary is returned. This is the default behavior for development and testing.

## Assumptions

- The built-in Django `User` model is used for authentication (no custom user model).
- SQLite is used as the default database for simplicity; switch to PostgreSQL for production.
- Token authentication is provided via DRF's `authtoken` app.
- Patient and consultation endpoints require authentication (`IsAuthenticated`).
- AI summary generation falls back to a mock response when no OpenAI API key is configured.
- Only `GET` and `POST` methods are exposed on patient and consultation endpoints (no PUT/PATCH/DELETE) as per the requirements.
- Consultations are ordered by most recent first (`-created_at`).
