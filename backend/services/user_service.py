from sqlalchemy.orm import Session
from sqlalchemy import func

from models.user import User


def get_all_users(
    db: Session,
    institution_id: int,
    limit: int = 20,
    offset: int = 0,
    role: str | None = None,
    is_active: bool | None = None,
    search: str | None = None
):
    query = db.query(User).filter(
        User.institution_id == institution_id
    )

    if role is not None:
        query = query.filter(User.role == role)

    if is_active is not None:
        query = query.filter(User.is_active == is_active)

    if search and search.strip():
        query = query.filter(
            User.email.ilike(f"%{search.strip()}%")
        )

    total = query.count()

    items = (
        query
        .order_by(User.user_id)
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


def get_user_by_id(
    db: Session,
    user_id: int,
    institution_id: int
):
    return db.query(User).filter(
        User.user_id == user_id,
        User.institution_id == institution_id
    ).first()


def update_user(
    db: Session,
    user: User,
    updates: dict
):
    if "email" in updates:
        if updates["email"] is None:
            return "invalid_update"

        email = str(updates["email"]).lower()

        existing = db.query(User).filter(
            func.lower(User.email) == email,
            User.user_id != user.user_id
        ).first()

        if existing:
            return "duplicate"

        updates["email"] = email

    if any(value is None for value in updates.values()):
        return "invalid_update"

    for field, value in updates.items():
        setattr(user, field, value)

    db.commit()
    db.refresh(user)

    return user


def deactivate_user(db: Session, user: User):
    user.is_active = False

    db.commit()
    db.refresh(user)

    return user
