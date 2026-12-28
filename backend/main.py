
from fastapi import FastAPI

from routers.institution import router as institution_router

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


app.include_router(
    institution_router,
    prefix="/api/v1"
)
