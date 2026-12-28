
from sqlalchemy.orm import Session

from models.institution import Institution
from schemas.institution import InstitutionCreate, InstitutionUpdate


def create_institution(db: Session, data: InstitutionCreate):
    existing = db.query(Institution).filter(
        Institution.institution_code == data.institution_code
    ).first()

    if existing:
        return None

    institution = Institution(**data.model_dump())

    db.add(institution)
    db.commit()
    db.refresh(institution)

    return institution


def get_all_institutions(db: Session):
    return db.query(Institution).order_by(
        Institution.institution_id
    ).all()


def get_institution_by_id(db: Session, institution_id: int):
    return db.get(Institution, institution_id)


def update_institution(
    db: Session,
    institution_id: int,
    data: InstitutionUpdate
):
    institution = db.get(Institution, institution_id)

    if not institution:
        return None

    updates = data.model_dump(exclude_unset=True)

    if "institution_code" in updates:
        existing = db.query(Institution).filter(
            Institution.institution_code == updates["institution_code"],
            Institution.institution_id != institution_id
        ).first()

        if existing:
            return "duplicate"

    for field, value in updates.items():
        setattr(institution, field, value)

    db.commit()
    db.refresh(institution)

    return institution


def deactivate_institution(db: Session, institution_id: int):
    institution = db.get(Institution, institution_id)

    if not institution:
        return None

    institution.is_active = False

    db.commit()
    db.refresh(institution)

    return institution
