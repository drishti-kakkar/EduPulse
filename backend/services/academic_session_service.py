
from sqlalchemy.orm import Session

from models.academic_session import AcademicSession
from models.institution import Institution
from schemas.academic_session import (
    AcademicSessionCreate,
    AcademicSessionUpdate
)


def create_academic_session(
    db: Session,
    data: AcademicSessionCreate
):
    institution = db.get(Institution, data.institution_id)

    if not institution:
        return "institution_not_found"

    existing = db.query(AcademicSession).filter(
        AcademicSession.institution_id == data.institution_id,
        AcademicSession.session_name == data.session_name
    ).first()

    if existing:
        return "duplicate"

    session = AcademicSession(**data.model_dump())

    db.add(session)
    db.commit()
    db.refresh(session)

    return session


def get_all_academic_sessions(db: Session):
    return db.query(AcademicSession).order_by(
        AcademicSession.session_id
    ).all()


def get_academic_session_by_id(
    db: Session,
    session_id: int
):
    return db.get(AcademicSession, session_id)


def update_academic_session(
    db: Session,
    session_id: int,
    data: AcademicSessionUpdate
):
    session = db.get(AcademicSession, session_id)

    if not session:
        return None

    updates = data.model_dump(exclude_unset=True)

    if not updates:
        return "empty_update"

    # Required fields cannot be explicitly set to null.
    for field in ("session_name", "start_date", "end_date"):
        if field in updates and updates[field] is None:
            return "invalid_update"

    new_start = updates.get("start_date", session.start_date)
    new_end = updates.get("end_date", session.end_date)

    if new_end <= new_start:
        return "invalid_dates"

    if "session_name" in updates:
        existing = db.query(AcademicSession).filter(
            AcademicSession.institution_id == session.institution_id,
            AcademicSession.session_name == updates["session_name"],
            AcademicSession.session_id != session_id
        ).first()

        if existing:
            return "duplicate"

    for field, value in updates.items():
        setattr(session, field, value)

    db.commit()
    db.refresh(session)

    return session


def deactivate_academic_session(
    db: Session,
    session_id: int
):
    session = db.get(AcademicSession, session_id)

    if not session:
        return None

    session.is_active = False

    db.commit()
    db.refresh(session)

    return session
