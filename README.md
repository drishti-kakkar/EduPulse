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

- **Admin:** Manages institutional academic structures and configurations.
- **Teacher:** Creates assessments, evaluates submissions and monitors performance.
- **Student:** Attempts assessments and views academic performance.

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React, TypeScript |
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Database Migrations | Alembic |
| Validation | Pydantic |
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

React Frontend → FastAPI Backend → SQLAlchemy → PostgreSQL

## Current Development Status

**Phase 1 — Backend and Database Foundation:** Completed

- Project structure established.
- Python virtual environment configured.
- FastAPI application created.
- PostgreSQL database configured.
- Initial database schema created with 25 tables.
- SQLAlchemy and Psycopg integrated.
- Database connectivity verified through FastAPI.

Further development, testing and integration are in progress.

## Project Structure

```text
EduPulse/
├── frontend/
├── backend/
│   ├── main.py
│   ├── database.py
│   └── requirements.txt
├── docs/
│   └── PROJECT_BLUEPRINT.md
├── tests/
├── scripts/
├── .gitignore
└── README.md
```

## Local Development Setup

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install backend dependencies:

```bash
pip install -r backend/requirements.txt
```

4. Configure the local `.env` file with your PostgreSQL connection string.
5. Start the backend from the `backend` directory:

```bash
uvicorn main:app --reload
```

6. Open the API documentation:

`http://127.0.0.1:8000/docs`

## Future Scope

- Interactive academic dashboards.
- Advanced assessment analytics.
- Evidence-based learning gap detection.
- AI-assisted academic insights.
- Deployment and production readiness.

## Project Status

EduPulse is an actively developed academic technology project. Features listed as planned are not yet implemented.

---

**Built as a practical exploration of full-stack development, database engineering and academic intelligence systems.**