
from fastapi import FastAPI

app = FastAPI(
    title="EduPulse API",
    description="Academic Assessment and Intelligence Platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to EduPulse!",
        "status": "Backend is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "EduPulse"
    }
