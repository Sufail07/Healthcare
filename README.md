# Healthcare Backend API

A Django REST Framework backend for healthcare management with JWT authentication and PostgreSQL.

## Features

- **User Authentication**: JWT-based authentication with email/password
- **Patient Management**: CRUD operations for patient records
- **Doctor Management**: CRUD operations for doctor profiles
- **Patient-Doctor Mapping**: Assign doctors to patients
- **Role-based Access**: Authenticated users only for protected endpoints

## Tech Stack

- Django 6.1
- Django REST Framework 3.18
- PostgreSQL 15
- djangorestframework-simplejwt 5.5
- Python 3.12
- Docker & Docker Compose

## Quick Start

### With Docker (Recommended)

```bash
# Clone and navigate to project
cd Healthcare

# Start services
docker-compose up
```

Access the API at `http://localhost:8000/api/`

### Local Development

```bash
# Create virtual environment
uv venv

# Install dependencies
uv sync

# Set up PostgreSQL database
# Ensure PostgreSQL is running on localhost:5432

# Run migrations
cd healthcare
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Start development server
python manage.py runserver
```

## API Endpoints

### Authentication
- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login and get JWT token

### Patients
- `POST /api/patients/` - Create patient (Authenticated)
- `GET /api/patients/` - List user's patients (Authenticated)
- `GET /api/patients/<id>/` - Get patient details
- `PUT /api/patients/<id>/` - Update patient
- `DELETE /api/patients/<id>/` - Delete patient

### Doctors
- `POST /api/doctors/` - Create doctor (Authenticated)
- `GET /api/doctors/` - List all doctors
- `GET /api/doctors/<id>/` - Get doctor details
- `PUT /api/doctors/<id>/` - Update doctor
- `DELETE /api/doctors/<id>/` - Delete doctor

### Mappings
- `POST /api/mappings/` - Assign doctor to patient
- `GET /api/mappings/` - List all mappings
- `GET /api/mappings/patient/<patient_id>/` - Get patient's doctors
- `DELETE /api/mappings/<id>/` - Remove mapping

## Project Structure

```
healthcare/
├── core/                    # Main application
│   ├── migrations/          # Database migrations
│   ├── models.py           # Data models (User, Patient, Doctor, Mapping)
│   ├── serializers.py      # API serializers
│   ├── views.py            # API views
│   ├── urls.py             # URL routing
│   └── managers.py         # Custom user manager
├── healthcare/              # Project settings
│   ├── settings.py         # Django configuration
│   ├── urls.py             # Root URL configuration
│   └── wsgi.py             # WSGI application
└── manage.py               # Django CLI
```

## Environment Variables

Configure via `.env` file or Docker environment:

```
DB_NAME=Healthcare
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

## Testing the API

Use Postman or curl:

```bash
# Register user
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{"name": "John Doe", "email": "john@example.com", "password": "password123"}'

# Login
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"email": "john@example.com", "password": "password123"}'

# Create patient (with JWT token)
curl -X POST http://localhost:8000/api/patients/ \
  -H "Authorization: Bearer <YOUR_JWT_TOKEN>" \
  -H "Content-Type: application/json" \
  -d '{"name": "Patient Name", "email": "patient@example.com", "date_of_birth": "1990-01-01", "address": "123 Main St", "phone_number": "1234567890"}'
```

