
from sqlalchemy.orm import Session

from models.program import Program
from models.department import Department
from models.institution import Institution
from schemas.program import ProgramCreate, ProgramUpdate


def create_program(db: Session, data: ProgramCreate):
    institution = db.get(Institution, data.institution_id)

    if not institution:
        return "institution_not_found"

    department = db.get(Department, data.department_id)

    if not department:
        return "department_not_found"

    if department.institution_id != data.institution_id:
        return "institution_mismatch"

    existing = db.query(Program).filter(
        Program.institution_id == data.institution_id,
        Program.program_code == data.program_code
    ).first()

    if existing:
        return "duplicate"

    program = Program(**data.model_dump())

    db.add(program)
    db.commit()
    db.refresh(program)

    return program


def get_all_programs(db: Session):
    return db.query(Program).order_by(
        Program.program_id
    ).all()


def get_program_by_id(db: Session, program_id: int):
    return db.get(Program, program_id)


def update_program(
    db: Session,
    program_id: int,
    data: ProgramUpdate
):
    program = db.get(Program, program_id)

    if not program:
        return None

    updates = data.model_dump(exclude_unset=True)

    # Prevent explicit null values for non-nullable fields.
    if any(value is None for field, value in updates.items()
           if field != "is_active"):
        return "invalid_update"

    if "department_id" in updates:
        department = db.get(Department, updates["department_id"])

        if not department:
            return "department_not_found"

        if department.institution_id != program.institution_id:
            return "institution_mismatch"

    if "program_code" in updates:
        existing = db.query(Program).filter(
            Program.institution_id == program.institution_id,
            Program.program_code == updates["program_code"],
            Program.program_id != program_id
        ).first()

        if existing:
            return "duplicate"

    for field, value in updates.items():
        setattr(program, field, value)

    db.commit()
    db.refresh(program)

    return program


def deactivate_program(db: Session, program_id: int):
    program = db.get(Program, program_id)

    if not program:
        return None

    program.is_active = False

    db.commit()
    db.refresh(program)

    return program
