# Mini Consultation Management System

A Django + Django REST Framework backend for managing patients, consultations, and AI-powered consultation summaries.

## Features

- Patient CRUD (create, list)
- Consultation CRUD (create, list) with filtering by patient
- AI-powered consultation summary generation (OpenAI or mock fallback)
- Token-based authentication (register + login)
- Swagger/OpenAPI documentation
- Pagination on all list endpoints
- Unit tests with full coverage of models, serializers, and API endpoints

## Tech Stack

- Python 3.10+
- Django 4.2
- Django REST Framework
- django-filter
- drf-spectacular (Swagger docs)
- OpenAI Python SDK

## Project Structure

```
Docspert/
├── config/              # Django project settings, root URL conf
├── apps/
│   ├── user/            # User registration & token auth
│   ├── patient/         # Patient model & API
│   └── consultation/    # Consultation model, API & AI service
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

The API will be available at `http://localhost:8000/api/`. Migrations run automatically on startup.

### Option B: Local development

#### 1. Clone & create virtual environment

```bash
git clone <repository-url>
cd Docspert
python3 -m venv venv
source venv/bin/activate
```

#### 2. Install dependencies

```bash
pip install -r requirements.txt
```

#### 3. Configure environment variables

```bash
cp .env.example .env
# Edit .env and set your SECRET_KEY and optionally OPENAI_API_KEY
```

#### 4. Run migrations

```bash
python3 manage.py migrate
```

#### 5. Create a superuser (optional, for admin panel)

```bash
python3 manage.py createsuperuser
```

#### 6. Run the development server

```bash
python3 manage.py runserver
```

The API will be available at `http://localhost:8000/api/`.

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

## API Documentation (Swagger)

Visit `http://localhost:8000/api/docs/` for interactive Swagger UI documentation.

## Running Tests

```bash
python3 manage.py test apps --verbosity=2
```

## AI Summary Integration

The system supports two modes for generating consultation summaries:

1. **OpenAI mode**: When `OPENAI_API_KEY` is set in `.env`, the system calls the OpenAI API (gpt-3.5-turbo) to generate a structured medical summary.
2. **Mock mode**: When `OPENAI_API_KEY` is empty or not set, a structured mock summary is returned. This is the default behavior for development and testing.

## Assumptions

- The built-in Django `User` model is used for authentication (no custom user model).
- SQLite is used as the default database for simplicity; switch to PostgreSQL for production.
- Token authentication is provided via DRF's `authtoken` app. Endpoints are not permission-restricted by default for ease of testing.
- AI summary generation falls back to a mock response when no OpenAI API key is configured.
- Only `GET` and `POST` methods are exposed on patient and consultation endpoints (no PUT/PATCH/DELETE) as per the requirements.
- Consultations are ordered by most recent first (`-created_at`).
