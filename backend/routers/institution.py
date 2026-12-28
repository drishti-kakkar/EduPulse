
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from schemas.institution import (
    InstitutionCreate,
    InstitutionUpdate,
    InstitutionResponse,
)
from services import institution_service

router = APIRouter(
    prefix="/institutions",
    tags=["Institutions"]
)


@router.post(
    "/",
    response_model=InstitutionResponse,
    status_code=status.HTTP_201_CREATED
)
def create_institution(
    data: InstitutionCreate,
    db: Session = Depends(get_db)
):
    institution = institution_service.create_institution(db, data)

    if institution is None:
        raise HTTPException(
            status_code=409,
            detail="Institution code already exists."
        )

    return institution


@router.get("/", response_model=list[InstitutionResponse])
def get_institutions(db: Session = Depends(get_db)):
    return institution_service.get_all_institutions(db)


@router.get("/{institution_id}", response_model=InstitutionResponse)
def get_institution(
    institution_id: int,
    db: Session = Depends(get_db)
):
    institution = institution_service.get_institution_by_id(
        db, institution_id
    )

    if institution is None:
        raise HTTPException(status_code=404, detail="Institution not found.")

    return institution


@router.patch("/{institution_id}", response_model=InstitutionResponse)
def update_institution(
    institution_id: int,
    data: InstitutionUpdate,
    db: Session = Depends(get_db)
):
    institution = institution_service.update_institution(
        db, institution_id, data
    )

    if institution is None:
        raise HTTPException(status_code=404, detail="Institution not found.")

    if institution == "duplicate":
        raise HTTPException(status_code=409, detail="Institution code already exists.")

    return institution


@router.patch(
    "/{institution_id}/deactivate",
    response_model=InstitutionResponse
)
def deactivate_institution(
    institution_id: int,
    db: Session = Depends(get_db)
):
    institution = institution_service.deactivate_institution(
        db, institution_id
    )

    if institution is None:
        raise HTTPException(status_code=404, detail="Institution not found.")

    return institution
