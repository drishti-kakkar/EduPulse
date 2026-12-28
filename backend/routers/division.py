
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from schemas.division import (
    DivisionCreate,
    DivisionUpdate,
    DivisionResponse
)
from services import division_service


router = APIRouter(
    prefix="/divisions",
    tags=["Divisions"]
)


@router.post(
    "/",
    response_model=DivisionResponse,
    status_code=status.HTTP_201_CREATED
)
def create_division(
    data: DivisionCreate,
    db: Session = Depends(get_db)
):
    result = division_service.create_division(db, data)

    errors = {
        "semester_not_found": (
            404,
            "Semester not found."
        ),
        "duplicate": (
            409,
            "This division code already exists for this semester."
        )
    }

    if isinstance(result, str) and result in errors:
        code, message = errors[result]
        raise HTTPException(status_code=code, detail=message)

    return result


@router.get("/", response_model=list[DivisionResponse])
def get_divisions(db: Session = Depends(get_db)):
    return division_service.get_all_divisions(db)


@router.get("/{division_id}", response_model=DivisionResponse)
def get_division(
    division_id: int,
    db: Session = Depends(get_db)
):
    result = division_service.get_division_by_id(db, division_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Division not found."
        )

    return result


@router.patch("/{division_id}", response_model=DivisionResponse)
def update_division(
    division_id: int,
    data: DivisionUpdate,
    db: Session = Depends(get_db)
):
    result = division_service.update_division(
        db, division_id, data
    )

    errors = {
        "duplicate": (
            409,
            "This division code already exists for this semester."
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
            detail="Division not found."
        )

    if isinstance(result, str) and result in errors:
        code, message = errors[result]
        raise HTTPException(status_code=code, detail=message)

    return result
