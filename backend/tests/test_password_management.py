from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from models.institution import Institution
from models.user import User
from core.security import hash_password, verify_password, create_access_token


def setup_password_test_user(db: Session):
    institution = Institution(
        institution_name="Password Test Institution",
        institution_code="PASSWDTEST",
        is_active=True
    )
    db.add(institution)
    db.flush()

    user = User(
        institution_id=institution.institution_id,
        email="passwordtest@example.com",
        password_hash=hash_password("AdminPass123"),
        role="admin"
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    return user


def get_headers(user):
    token = create_access_token({"sub": str(user.user_id)})
    return {"Authorization": f"Bearer {token}"}


def test_change_password_success(client: TestClient, db_session: Session):
    user = setup_password_test_user(db_session)

    response = client.patch(
        "/api/v1/auth/change-password",
        headers=get_headers(user),
        json={
            "current_password": "AdminPass123",
            "new_password": "NewAdminPass456"
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Password changed successfully."

    db_session.refresh(user)
    assert verify_password("NewAdminPass456", user.password_hash)
    assert not verify_password("AdminPass123", user.password_hash)


def test_change_password_wrong_current_password(client: TestClient, db_session: Session):
    user = setup_password_test_user(db_session)
    old_hash = user.password_hash

    response = client.patch(
        "/api/v1/auth/change-password",
        headers=get_headers(user),
        json={
            "current_password": "WrongPassword123",
            "new_password": "NewAdminPass456"
        }
    )

    assert response.status_code == 400
    assert response.json()["error"] == "BAD_REQUEST"
    assert response.json()["message"] == "Current password is incorrect."

    db_session.refresh(user)
    assert user.password_hash == old_hash


def test_change_password_same_password(client: TestClient, db_session: Session):
    user = setup_password_test_user(db_session)

    response = client.patch(
        "/api/v1/auth/change-password",
        headers=get_headers(user),
        json={
            "current_password": "AdminPass123",
            "new_password": "AdminPass123"
        }
    )

    assert response.status_code == 400
    assert response.json()["error"] == "BAD_REQUEST"
    assert response.json()["message"] == "New password must be different from current password."


def test_change_password_unauthenticated(client: TestClient):
    response = client.patch(
        "/api/v1/auth/change-password",
        json={
            "current_password": "AdminPass123",
            "new_password": "NewAdminPass456"
        }
    )

    assert response.status_code == 401


def test_change_password_short_new_password(client: TestClient, db_session: Session):
    user = setup_password_test_user(db_session)

    response = client.patch(
        "/api/v1/auth/change-password",
        headers=get_headers(user),
        json={
            "current_password": "AdminPass123",
            "new_password": "short"
        }
    )

    assert response.status_code == 422
