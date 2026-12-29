
from sqlalchemy.orm import Session

from models.program import Program
from models.department import Department
from models.institution import Institution
from schemas.program import ProgramCreate, ProgramUpdate

from models.academic_year import AcademicYear
from models.semester import Semester
from models.division import Division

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


def get_all_programs(
    db: Session,
    limit: int = 20,
    offset: int = 0,
    institution_id: int | None = None,
    department_id: int | None = None,
    is_active: bool | None = None,
    search: str | None = None
):
    query = db.query(Program)

    # Apply filters
    if institution_id is not None:
        query = query.filter(
            Program.institution_id == institution_id
        )

    if department_id is not None:
        query = query.filter(
            Program.department_id == department_id
        )

    if is_active is not None:
        query = query.filter(
            Program.is_active == is_active
        )

    # Case-insensitive search
    if search and search.strip():
        search_term = f"%{search.strip()}%"

        query = query.filter(
            Program.program_name.ilike(search_term) |
            Program.program_code.ilike(search_term)
        )

    # Count matching records before pagination
    total = query.count()

    # Stable ordering and pagination
    items = (
        query
        .order_by(Program.program_id)
        .offset(offset)
        .limit(limit)
        .all()
    )

    return {
        "items": items,
        "total": total,
        "limit": limit,
        "offset": offset
    }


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

def get_academic_structure(db: Session, program_id: int):
    program = db.get(Program, program_id)

    if not program:
        return None

    rows = (
        db.query(AcademicYear, Semester, Division)
        .outerjoin(
            Semester,
            AcademicYear.academic_year_id == Semester.academic_year_id
        )
        .outerjoin(
            Division,
            Semester.semester_id == Division.semester_id
        )
        .filter(AcademicYear.program_id == program_id)
        .order_by(
            AcademicYear.year_number,
            Semester.semester_number,
            Division.division_id
        )
        .all()
    )

    academic_years = {}

    for academic_year, semester, division in rows:
        year_id = academic_year.academic_year_id

        if year_id not in academic_years:
            academic_years[year_id] = {
                "academic_year_id": year_id,
                "year_number": academic_year.year_number,
                "year_name": academic_year.year_name,
                "semesters": {}
            }

        if semester is None:
            continue

        semester_id = semester.semester_id
        semesters = academic_years[year_id]["semesters"]

        if semester_id not in semesters:
            semesters[semester_id] = {
                "semester_id": semester_id,
                "semester_number": semester.semester_number,
                "semester_name": semester.semester_name,
                "divisions": []
            }

        if division is not None:
            semesters[semester_id]["divisions"].append({
                "division_id": division.division_id,
                "division_name": division.division_name,
                "division_code": division.division_code,
                "is_active": division.is_active
            })

    result = []

    for year in academic_years.values():
        year["semesters"] = list(year["semesters"].values())
        result.append(year)

    return {
        "program_id": program.program_id,
        "program_name": program.program_name,
        "program_code": program.program_code,
        "duration_years": program.duration_years,
        "academic_years": result
    }