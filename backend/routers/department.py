
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from schemas.department import (
    DepartmentCreate,
    DepartmentUpdate,
    DepartmentResponse,
)
from services import department_service

router = APIRouter(
    prefix="/departments",
    tags=["Departments"]
)


@router.post(
    "/",
    response_model=DepartmentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_department(
    data: DepartmentCreate,
    db: Session = Depends(get_db)
):
    department = department_service.create_department(db, data)

    if department == "institution_not_found":
        raise HTTPException(
            status_code=404,
            detail="Institution not found."
        )

    if department == "duplicate":
        raise HTTPException(
            status_code=409,
            detail="Department code already exists in this institution."
        )

    return department


@router.get("/", response_model=list[DepartmentResponse])
def get_departments(db: Session = Depends(get_db)):
    return department_service.get_all_departments(db)


@router.get("/{department_id}", response_model=DepartmentResponse)
def get_department(
    department_id: int,
    db: Session = Depends(get_db)
):
    department = department_service.get_department_by_id(
        db, department_id
    )

    if department is None:
        raise HTTPException(
            status_code=404,
            detail="Department not found."
        )

    return department


@router.patch("/{department_id}", response_model=DepartmentResponse)
def update_department(
    department_id: int,
    data: DepartmentUpdate,
    db: Session = Depends(get_db)
):
    department = department_service.update_department(
        db, department_id, data
    )

    if department is None:
        raise HTTPException(
            status_code=404,
            detail="Department not found."
        )

    if department == "duplicate":
        raise HTTPException(
            status_code=409,
            detail="Department code already exists in this institution."
        )

    return department


@router.patch(
    "/{department_id}/deactivate",
    response_model=DepartmentResponse
)
def deactivate_department(
    department_id: int,
    db: Session = Depends(get_db)
):
    department = department_service.deactivate_department(
        db, department_id
    )

    if department is None:
        raise HTTPException(
            status_code=404,
            detail="Department not found."
        )

    return department
