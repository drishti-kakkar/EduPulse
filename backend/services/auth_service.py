
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from sqlalchemy import func

from models.user import User
from models.institution import Institution
from models.student import Student
from models.teacher import Teacher

from schemas.user import UserCreate
from core.security import (
    hash_password,
    verify_password,
    create_access_token
)


def create_user(db: Session, data: UserCreate):

    # Verify institution exists and is active
    institution = db.get(Institution, data.institution_id)

    if not institution or institution.is_active is False:
        return "invalid_institution"

    # Validate academic identity based on role
    if data.role == "student":

        if not data.student_id or data.teacher_id is not None:
            return "invalid_identity"

        student = db.get(Student, data.student_id)

        if (
            not student
            or student.institution_id != data.institution_id
            or student.is_active is False
        ):
            return "invalid_identity"

    elif data.role == "teacher":

        if not data.teacher_id or data.student_id is not None:
            return "invalid_identity"

        teacher = db.get(Teacher, data.teacher_id)

        if (
            not teacher
            or teacher.institution_id != data.institution_id
        ):
            return "invalid_identity"

    else:
        return "invalid_role"

    # Normalize email and check for duplicates
    email = str(data.email).lower()

    existing = db.query(User).filter(
        func.lower(User.email) == email
    ).first()

    if existing:
        return "duplicate"

    # Create user with securely hashed password
    user = User(
        institution_id=data.institution_id,
        email=email,
        password_hash=hash_password(data.password),
        role=data.role,
        student_id=data.student_id,
        teacher_id=data.teacher_id
    )

    try:
        db.add(user)
        db.commit()
        db.refresh(user)
        return user

    except IntegrityError as exc:
        db.rollback()

        constraint_name = getattr(
            getattr(exc.orig, "diag", None),
            "constraint_name",
            None
        )

        if constraint_name == "uq_user_email":
            return "duplicate"

        raise


def authenticate_user(db: Session, email: str, password: str):

    email = email.lower()

    user = db.query(User).filter(
        func.lower(User.email) == email
    ).first()

    if not user:
        return None

    if not user.is_active:
        return None

    if not verify_password(password, user.password_hash):
        return None

    # Generate JWT access token
    token = create_access_token({
        "sub": str(user.user_id)
    })

    return user, token


def change_user_password(
    db: Session,
    user: User,
    current_password: str,
    new_password: str
):
    if not verify_password(current_password, user.password_hash):
        return "invalid_current_password"

    if current_password == new_password:
        return "same_password"

    user.password_hash = hash_password(new_password)

    db.commit()
    db.refresh(user)

    return user
