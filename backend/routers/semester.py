
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from schemas.semester import (
    SemesterCreate,
    SemesterUpdate,
    SemesterResponse
)
from services import semester_service


router = APIRouter(
    prefix="/semesters",
    tags=["Semesters"]
)


@router.post(
    "/",
    response_model=SemesterResponse,
    status_code=status.HTTP_201_CREATED
)
def create_semester(
    data: SemesterCreate,
    db: Session = Depends(get_db)
):
    result = semester_service.create_semester(db, data)

    errors = {
        "academic_year_not_found": (
            404,
            "Academic Year not found."
        ),
        "duplicate": (
            409,
            "This semester number already exists for this academic year."
        )
    }

    if isinstance(result, str) and result in errors:
        code, message = errors[result]
        raise HTTPException(status_code=code, detail=message)

    return result


@router.get("/", response_model=list[SemesterResponse])
def get_semesters(db: Session = Depends(get_db)):
    return semester_service.get_all_semesters(db)


@router.get("/{semester_id}", response_model=SemesterResponse)
def get_semester(
    semester_id: int,
    db: Session = Depends(get_db)
):
    result = semester_service.get_semester_by_id(db, semester_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Semester not found."
        )

    return result


@router.patch("/{semester_id}", response_model=SemesterResponse)
def update_semester(
    semester_id: int,
    data: SemesterUpdate,
    db: Session = Depends(get_db)
):
    result = semester_service.update_semester(
        db, semester_id, data
    )

    errors = {
        "duplicate": (
            409,
            "This semester number already exists for this academic year."
        ),
        "invalid_update": (
            422,
            "Non-nullable fields cannot be set to null."
        ),
        "empty_update": (
            422,
            "At least one field must be provided for update."
        )
    }

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Semester not found."
        )

    if isinstance(result, str) and result in errors:
        code, message = errors[result]
        raise HTTPException(status_code=code, detail=message)

    return result
