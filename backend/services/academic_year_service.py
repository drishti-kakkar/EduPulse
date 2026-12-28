
from sqlalchemy.orm import Session

from models.academic_year import AcademicYear
from models.program import Program
from schemas.academic_year import AcademicYearCreate, AcademicYearUpdate


def create_academic_year(db: Session, data: AcademicYearCreate):
    program = db.get(Program, data.program_id)

    if not program:
        return "program_not_found"

    existing = db.query(AcademicYear).filter(
        AcademicYear.program_id == data.program_id,
        AcademicYear.year_number == data.year_number
    ).first()

    if existing:
        return "duplicate"

    academic_year = AcademicYear(**data.model_dump())

    db.add(academic_year)
    db.commit()
    db.refresh(academic_year)

    return academic_year


def get_all_academic_years(db: Session):
    return db.query(AcademicYear).order_by(
        AcademicYear.academic_year_id
    ).all()


def get_academic_year_by_id(db: Session, academic_year_id: int):
    return db.get(AcademicYear, academic_year_id)


def update_academic_year(
    db: Session,
    academic_year_id: int,
    data: AcademicYearUpdate
):
    academic_year = db.get(AcademicYear, academic_year_id)

    if not academic_year:
        return None

    updates = data.model_dump(exclude_unset=True)

    if not updates:
        return "empty_update"

    if any(value is None for value in updates.values()):
        return "invalid_update"

    if "year_number" in updates:
        existing = db.query(AcademicYear).filter(
            AcademicYear.program_id == academic_year.program_id,
            AcademicYear.year_number == updates["year_number"],
            AcademicYear.academic_year_id != academic_year_id
        ).first()

        if existing:
            return "duplicate"

    for field, value in updates.items():
        setattr(academic_year, field, value)

    db.commit()
    db.refresh(academic_year)

    return academic_year
