
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from database import get_db
from schemas.program import (
    ProgramCreate,
    ProgramUpdate,
    ProgramResponse,
    ProgramStructureResponse,
)
from services import program_service

router = APIRouter(
    prefix="/programs",
    tags=["Programs"]
)


@router.post(
    "/",
    response_model=ProgramResponse,
    status_code=status.HTTP_201_CREATED
)
def create_program(
    data: ProgramCreate,
    db: Session = Depends(get_db)
):
    program = program_service.create_program(db, data)

    errors = {
        "institution_not_found": (404, "Institution not found."),
        "department_not_found": (404, "Department not found."),
        "institution_mismatch": (
            400,
            "Department does not belong to the specified institution."
        ),
        "duplicate": (
            409,
            "Program code already exists in this institution."
        )
    }

    if isinstance(program, str) and program in errors:
        code, message = errors[program]
        raise HTTPException(status_code=code, detail=message)

    return program


@router.get("/", response_model=list[ProgramResponse])
def get_programs(db: Session = Depends(get_db)):
    return program_service.get_all_programs(db)


# Keep this route before /{program_id}
@router.get(
    "/{program_id}/academic-structure",
    response_model=ProgramStructureResponse
)
def get_program_academic_structure(
    program_id: int,
    db: Session = Depends(get_db)
):
    structure = program_service.get_academic_structure(
        db,
        program_id
    )

    if structure is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Program not found."
        )

    return structure


@router.get("/{program_id}", response_model=ProgramResponse)
def get_program(
    program_id: int,
    db: Session = Depends(get_db)
):
    program = program_service.get_program_by_id(db, program_id)

    if program is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Program not found."
        )

    return program


@router.patch("/{program_id}", response_model=ProgramResponse)
def update_program(
    program_id: int,
    data: ProgramUpdate,
    db: Session = Depends(get_db)
):
    program = program_service.update_program(db, program_id, data)

    errors = {
        "department_not_found": (404, "Department not found."),
        "institution_mismatch": (
            400,
            "Department does not belong to this program's institution."
        ),
        "duplicate": (
            409,
            "Program code already exists in this institution."
        ),
        "invalid_update": (
            422,
            "Non-nullable fields cannot be set to null."
        )
    }

    if program is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Program not found."
        )

    if isinstance(program, str) and program in errors:
        code, message = errors[program]
        raise HTTPException(status_code=code, detail=message)

    return program


@router.patch(
    "/{program_id}/deactivate",
    response_model=ProgramResponse
)
def deactivate_program(
    program_id: int,
    db: Session = Depends(get_db)
):
    program = program_service.deactivate_program(db, program_id)

    if program is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Program not found."
        )

    return program
