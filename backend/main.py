
from fastapi import FastAPI

from routers.institution import router as institution_router
from routers.department import router as department_router
from routers.program import router as program_router
from routers.academic_year import router as academic_year_router
from routers.academic_session import router as academic_session_router
from routers.semester import router as semester_router
from routers.division import router as division_router

app = FastAPI(
    title="EduPulse API",
    description="Academic Assessment and Intelligence Platform",
    version="1.0.0"
)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "EduPulse"
    }


app.include_router(institution_router, prefix="/api/v1")
app.include_router(department_router, prefix="/api/v1")
app.include_router(program_router, prefix="/api/v1")
app.include_router(academic_year_router, prefix="/api/v1")
app.include_router(academic_session_router, prefix="/api/v1")
app.include_router(semester_router, prefix="/api/v1")
app.include_router(division_router, prefix="/api/v1")