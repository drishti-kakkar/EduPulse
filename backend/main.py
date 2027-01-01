
import logging

from fastapi import FastAPI, Request, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from schemas.error import ErrorResponse, ErrorDetail

from routers.institution import router as institution_router
from routers.department import router as department_router
from routers.program import router as program_router
from routers.academic_year import router as academic_year_router
from routers.academic_session import router as academic_session_router
from routers.semester import router as semester_router
from routers.division import router as division_router

from routers.auth import router as auth_router
from routers.users import router as users_router

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


app = FastAPI(
    title="EduPulse API",
    description="Academic Assessment and Intelligence Platform",
    version="1.0.0"
)


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(
    request: Request,
    exc: StarletteHTTPException
):
    status_code = exc.status_code

    error_codes = {
        400: "BAD_REQUEST",
        401: "UNAUTHORIZED",
        403: "FORBIDDEN",
        404: "NOT_FOUND",
        409: "CONFLICT",
        422: "VALIDATION_ERROR",
        429: "TOO_MANY_REQUESTS",
    }

    message = (
        exc.detail
        if isinstance(exc.detail, str)
        else "The request could not be processed."
    )

    response = ErrorResponse(
        error=error_codes.get(status_code, "HTTP_ERROR"),
        message=message,
        path=request.url.path
    )

    return JSONResponse(
        status_code=status_code,
        content=response.model_dump(),
        headers=exc.headers
    )


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    details = [
        ErrorDetail(
            field=".".join(str(part) for part in error["loc"]),
            message=error["msg"],
            type=error["type"]
        )
        for error in exc.errors()
    ]

    response = ErrorResponse(
        error="VALIDATION_ERROR",
        message="Request validation failed.",
        details=details,
        path=request.url.path
    )

    return JSONResponse(
        status_code=422,
        content=response.model_dump()
    )


@app.exception_handler(Exception)
async def general_exception_handler(
    request: Request,
    exc: Exception
):
    logger.exception(
        "Unexpected error while processing %s",
        request.url.path
    )

    response = ErrorResponse(
        error="INTERNAL_SERVER_ERROR",
        message="An unexpected server error occurred.",
        path=request.url.path
    )

    return JSONResponse(
        status_code=500,
        content=response.model_dump()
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

app.include_router(auth_router, prefix="/api/v1")
app.include_router(users_router, prefix="/api/v1")
