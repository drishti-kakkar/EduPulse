
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from schemas.academic_session import (
    AcademicSessionCreate,
    AcademicSessionUpdate,
    AcademicSessionResponse
)
from services import academic_session_service


router = APIRouter(
    prefix="/academic-sessions",
    tags=["Academic Sessions"]
)


@router.post(
    "/",
    response_model=AcademicSessionResponse,
    status_code=status.HTTP_201_CREATED
)
def create_academic_session(
    data: AcademicSessionCreate,
    db: Session = Depends(get_db)
):
    result = academic_session_service.create_academic_session(db, data)

    if result == "institution_not_found":
        raise HTTPException(404, "Institution not found.")

    if result == "duplicate":
        raise HTTPException(409, "Session name already exists for this institution.")

    return result


@router.get("/", response_model=list[AcademicSessionResponse])
def get_academic_sessions(db: Session = Depends(get_db)):
    return academic_session_service.get_all_academic_sessions(db)


@router.get("/{session_id}", response_model=AcademicSessionResponse)
def get_academic_session(
    session_id: int,
    db: Session = Depends(get_db)
):
    result = academic_session_service.get_academic_session_by_id(
        db, session_id
    )

    if result is None:
        raise HTTPException(404, "Academic Session not found.")

    return result


@router.patch(
    "/{session_id}",
    response_model=AcademicSessionResponse
)
def update_academic_session(
    session_id: int,
    data: AcademicSessionUpdate,
    db: Session = Depends(get_db)
):
    result = academic_session_service.update_academic_session(
        db, session_id, data
    )

    errors = {
        "duplicate": (409, "Session name already exists for this institution."),
        "invalid_update": (422, "Required fields cannot be set to null."),
        "empty_update": (422, "At least one field must be provided."),
        "invalid_dates": (422, "end_date must be later than start_date.")
    }

    if result is None:
        raise HTTPException(404, "Academic Session not found.")

    if isinstance(result, str) and result in errors:
        code, message = errors[result]
        raise HTTPException(status_code=code, detail=message)

    return result


@router.patch(
    "/{session_id}/deactivate",
    response_model=AcademicSessionResponse
)
def deactivate_academic_session(
    session_id: int,
    db: Session = Depends(get_db)
):
    result = academic_session_service.deactivate_academic_session(
        db, session_id
    )

    if result is None:
        raise HTTPException(404, "Academic Session not found.")

    return result
