
from sqlalchemy.orm import Session

from models.division import Division
from models.semester import Semester
from schemas.division import DivisionCreate, DivisionUpdate


def create_division(db: Session, data: DivisionCreate):
    semester = db.get(Semester, data.semester_id)

    if not semester:
        return "semester_not_found"

    existing = db.query(Division).filter(
        Division.semester_id == data.semester_id,
        Division.division_code == data.division_code
    ).first()

    if existing:
        return "duplicate"

    division = Division(**data.model_dump())

    db.add(division)
    db.commit()
    db.refresh(division)

    return division


def get_all_divisions(db: Session):
    return db.query(Division).order_by(
        Division.division_id
    ).all()


def get_division_by_id(db: Session, division_id: int):
    return db.get(Division, division_id)


def update_division(
    db: Session,
    division_id: int,
    data: DivisionUpdate
):
    division = db.get(Division, division_id)

    if not division:
        return None

    updates = data.model_dump(exclude_unset=True)

    if not updates:
        return "empty_update"

    required_fields = {"division_name", "division_code"}

    if any(
        value is None
        for field, value in updates.items()
        if field in required_fields
    ):
        return "invalid_update"

    if "division_code" in updates:
        existing = db.query(Division).filter(
            Division.semester_id == division.semester_id,
            Division.division_code == updates["division_code"],
            Division.division_id != division_id
        ).first()

        if existing:
            return "duplicate"

    for field, value in updates.items():
        setattr(division, field, value)

    db.commit()
    db.refresh(division)

    return division
