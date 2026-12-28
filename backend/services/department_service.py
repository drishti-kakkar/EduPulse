
from sqlalchemy.orm import Session

from models.department import Department
from models.institution import Institution
from schemas.department import DepartmentCreate, DepartmentUpdate


def create_department(db: Session, data: DepartmentCreate):
    institution = db.get(Institution, data.institution_id)

    if not institution:
        return "institution_not_found"

    existing = db.query(Department).filter(
        Department.institution_id == data.institution_id,
        Department.department_code == data.department_code
    ).first()

    if existing:
        return "duplicate"

    department = Department(**data.model_dump())

    db.add(department)
    db.commit()
    db.refresh(department)

    return department


def get_all_departments(db: Session):
    return db.query(Department).order_by(
        Department.department_id
    ).all()


def get_department_by_id(db: Session, department_id: int):
    return db.get(Department, department_id)


def update_department(
    db: Session,
    department_id: int,
    data: DepartmentUpdate
):
    department = db.get(Department, department_id)

    if not department:
        return None

    updates = data.model_dump(exclude_unset=True)

    if "department_code" in updates:
        existing = db.query(Department).filter(
            Department.institution_id == department.institution_id,
            Department.department_code == updates["department_code"],
            Department.department_id != department_id
        ).first()

        if existing:
            return "duplicate"

    for field, value in updates.items():
        setattr(department, field, value)

    db.commit()
    db.refresh(department)

    return department


def deactivate_department(db: Session, department_id: int):
    department = db.get(Department, department_id)

    if not department:
        return None

    department.is_active = False

    db.commit()
    db.refresh(department)

    return department
