
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from schemas.academic_year import (
    AcademicYearCreate,
    AcademicYearUpdate,
    AcademicYearResponse
)
from services import academic_year_service


router = APIRouter(
    prefix="/academic-years",
    tags=["Academic Years"]
)


@router.post(
    "/",
    response_model=AcademicYearResponse,
    status_code=status.HTTP_201_CREATED
)
def create_academic_year(
    data: AcademicYearCreate,
    db: Session = Depends(get_db)
):
    result = academic_year_service.create_academic_year(db, data)

    errors = {
        "program_not_found": (404, "Program not found."),
        "duplicate": (
            409,
            "This year number already exists for this program."
        )
    }

    if isinstance(result, str) and result in errors:
        code, message = errors[result]
        raise HTTPException(status_code=code, detail=message)

    return result


@router.get("/", response_model=list[AcademicYearResponse])
def get_academic_years(db: Session = Depends(get_db)):
    return academic_year_service.get_all_academic_years(db)


@router.get("/{academic_year_id}", response_model=AcademicYearResponse)
def get_academic_year(
    academic_year_id: int,
    db: Session = Depends(get_db)
):
    result = academic_year_service.get_academic_year_by_id(
        db, academic_year_id
    )

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Academic Year not found."
        )

    return result


@router.patch("/{academic_year_id}", response_model=AcademicYearResponse)
def update_academic_year(
    academic_year_id: int,
    data: AcademicYearUpdate,
    db: Session = Depends(get_db)
):
    result = academic_year_service.update_academic_year(
        db, academic_year_id, data
    )

    errors = {
        "duplicate": (
            409,
            "This year number already exists for this program."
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
            detail="Academic Year not found."
        )

    if isinstance(result, str) and result in errors:
        code, message = errors[result]
        raise HTTPException(status_code=code, detail=message)

    return result
