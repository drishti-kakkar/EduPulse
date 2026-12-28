
from sqlalchemy.orm import Session

from models.semester import Semester
from models.academic_year import AcademicYear
from schemas.semester import SemesterCreate, SemesterUpdate


def create_semester(db: Session, data: SemesterCreate):
    academic_year = db.get(AcademicYear, data.academic_year_id)

    if not academic_year:
        return "academic_year_not_found"

    existing = db.query(Semester).filter(
        Semester.academic_year_id == data.academic_year_id,
        Semester.semester_number == data.semester_number
    ).first()

    if existing:
        return "duplicate"

    semester = Semester(**data.model_dump())

    db.add(semester)
    db.commit()
    db.refresh(semester)

    return semester


def get_all_semesters(db: Session):
    return db.query(Semester).order_by(
        Semester.semester_id
    ).all()


def get_semester_by_id(db: Session, semester_id: int):
    return db.get(Semester, semester_id)


def update_semester(
    db: Session,
    semester_id: int,
    data: SemesterUpdate
):
    semester = db.get(Semester, semester_id)

    if not semester:
        return None

    updates = data.model_dump(exclude_unset=True)

    if not updates:
        return "empty_update"

    if any(value is None for value in updates.values()):
        return "invalid_update"

    if "semester_number" in updates:
        existing = db.query(Semester).filter(
            Semester.academic_year_id == semester.academic_year_id,
            Semester.semester_number == updates["semester_number"],
            Semester.semester_id != semester_id
        ).first()

        if existing:
            return "duplicate"

    for field, value in updates.items():
        setattr(semester, field, value)

    db.commit()
    db.refresh(semester)

    return semester
