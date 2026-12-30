
# EduPulse — Academic Assessment & Intelligence Platform

EduPulse is a full-stack academic assessment and intelligence platform designed to help educational institutions manage assessments, evaluate student performance and generate meaningful academic insights.

The platform aims to connect academic management, assessment workflows and data-driven learning support through a unified system.

## Project Objectives

- Simplify academic assessment management.
- Support teachers in creating and evaluating assessments.
- Provide students with access to assessments and performance insights.
- Analyse student and class-level performance.
- Identify potential learning gaps using assessment evidence.
- Support informed academic decision-making.

## User Roles

- **Admin:** Manages institutional academic structures, configurations and user accounts.
- **Teacher:** Creates assessments, evaluates submissions and monitors performance.
- **Student:** Attempts assessments and views academic performance.

## Authentication & Authorization

EduPulse implements JWT-based authentication and role-based access control.

Implemented security features:

- Secure password hashing using Argon2.
- JWT access token generation and validation.
- Admin-controlled student and teacher registration.
- Protected API endpoints using HTTP Bearer authentication.
- Role-based access restrictions.
- Active account validation.
- Secure password handling and environment-based JWT secret management.

### Authentication API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/v1/auth/login` | Authenticate users |
| POST | `/api/v1/auth/register` | Register student/teacher accounts |
| GET | `/api/v1/auth/me` | Retrieve authenticated user details |

For implementation details, see:
- [Authentication Documentation](docs/AUTHENTICATION.md)
- [JWT Authentication Flow](docs/AUTH_FLOW.md)
- [Authentication API Examples](docs/API_EXAMPLES.md)

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React, TypeScript |
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Database Migrations | Alembic |
| Validation | Pydantic |
| Authentication | JWT, PyJWT |
| Password Security | Argon2 |
| Testing | Pytest |
| Version Control | Git, GitHub |

## Planned Core Modules

1. Institutional and academic management
2. User authentication and role-based access
3. Student and teacher management
4. Assessment creation and delivery
5. Automated objective evaluation
6. Marks management and audit trails
7. Student performance analytics
8. Learning gap identification
9. Academic readiness insights

## Architecture

```text
React Frontend
      |
      v
FastAPI Backend
      |
      v
Authentication & Business Logic
      |
      v
SQLAlchemy ORM
      |
      v
PostgreSQL Database
```

## Current Development Status

**Backend Development — Milestones 1–11 Completed**

Implemented modules and capabilities:

- Institution API CRUD
- Department API CRUD
- Program API CRUD
- Academic Year API CRUD
- Academic Session API CRUD
- Semester API CRUD
- Division API CRUD
- Academic Structure APIs
- Program pagination, filtering and search
- Standardized API error handling
- JWT-based authentication
- Argon2 password hashing
- Admin account provisioning
- Student and teacher registration
- Login and current-user APIs
- Protected endpoints and role-based authorization

**Testing:** 98 automated tests passed at M11 completion.

**Next Milestone:** User Management APIs.

## Project Structure

```text
EduPulse/
├── frontend/
├── backend/
│   ├── core/
│   │   └── security.py
│   ├── dependencies/
│   │   └── auth.py
│   ├── migrations/
│   │   └── versions/
│   ├── models/
│   │   └── user.py
│   ├── routers/
│   │   └── auth.py
│   ├── schemas/
│   │   ├── auth.py
│   │   └── user.py
│   ├── scripts/
│   │   └── create_admin.py
│   ├── services/
│   │   └── auth_service.py
│   ├── tests/
│   │   └── test_auth.py
│   ├── main.py
│   ├── database.py
│   └── requirements.txt
├── docs/
│   ├── PROJECT_BLUEPRINT.md
│   ├── AUTHENTICATION.md
│   ├── AUTH_FLOW.md
│   └── API_EXAMPLES.md
├── .gitignore
└── README.md
```

## Local Development Setup

### 1. Clone the Repository

```bash
git clone https://github.com/drishti-kakkar/EduPulse.git
cd EduPulse
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install Backend Dependencies

```bash
pip install -r backend/requirements.txt
```

### 4. Configure Environment Variables

Create a local `.env` file in the project root.

Configure the required PostgreSQL database connection and JWT settings.

Never commit `.env` or expose secret keys and credentials.

### 5. Start the Backend

Navigate to the backend directory:

```bash
cd backend
```

Run:

```bash
uvicorn main:app --reload
```

### 6. Open API Documentation

Visit:

`http://127.0.0.1:8000/docs`

## Testing

Run the backend test suite from the backend directory:

```bash
pytest -q
```

The test suite covers academic structure APIs, validation, error handling and authentication workflows.

## Future Scope

- Interactive academic dashboards.
- Advanced assessment analytics.
- Evidence-based learning gap detection.
- AI-assisted academic insights.
- Assessment monitoring and audit trails.
- Deployment and production readiness.

## Project Status

EduPulse is an actively developed academic technology project.

Implemented features are documented separately from planned and future modules. Development is progressing incrementally through tested milestones.

---

**Built as a practical exploration of full-stack development, database engineering, secure API development and academic intelligence systems.**
