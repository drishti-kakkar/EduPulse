from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from models.institution import Institution
from models.user import User
from core.security import hash_password, create_access_token


def setup_users(db: Session):
    institution = Institution(
        institution_name="User Management Test",
        institution_code="USERMGMT",
        is_active=True
    )
    db.add(institution)
    db.flush()

    admin = User(
        institution_id=institution.institution_id,
        email="users_admin@example.com",
        password_hash=hash_password("AdminPass123"),
        role="admin"
    )

    teacher = User(
        institution_id=institution.institution_id,
        email="users_teacher@example.com",
        password_hash=hash_password("TeacherPass123"),
        role="teacher"
    )

    inactive = User(
        institution_id=institution.institution_id,
        email="users_inactive@example.com",
        password_hash=hash_password("InactivePass123"),
        role="student",
        is_active=False
    )

    db.add_all([admin, teacher, inactive])
    db.commit()

    return institution, admin, teacher, inactive


def headers_for(user):
    token = create_access_token({"sub": str(user.user_id)})
    return {"Authorization": f"Bearer {token}"}


def test_list_users_success(client: TestClient, db_session: Session):
    institution, admin, teacher, inactive = setup_users(db_session)

    response = client.get(
        "/api/v1/users/",
        headers=headers_for(admin)
    )

    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 3
    assert len(data["items"]) == 3
    assert "password_hash" not in data["items"][0]


def test_list_users_filters_and_pagination(
    client: TestClient, db_session: Session
):
    institution, admin, teacher, inactive = setup_users(db_session)

    response = client.get(
        "/api/v1/users/?role=teacher&limit=1&offset=0",
        headers=headers_for(admin)
    )

    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 1
    assert len(data["items"]) == 1
    assert data["items"][0]["role"] == "teacher"


def test_list_users_search(
    client: TestClient, db_session: Session
):
    institution, admin, teacher, inactive = setup_users(db_session)

    response = client.get(
        "/api/v1/users/?search=teacher",
        headers=headers_for(admin)
    )

    assert response.status_code == 200
    assert response.json()["total"] == 1


def test_non_admin_cannot_list_users(
    client: TestClient, db_session: Session
):
    institution, admin, teacher, inactive = setup_users(db_session)

    response = client.get(
        "/api/v1/users/",
        headers=headers_for(teacher)
    )

    assert response.status_code == 403


def test_unauthenticated_cannot_list_users(client: TestClient):
    response = client.get("/api/v1/users/")
    assert response.status_code == 401


def test_get_user_success(
    client: TestClient, db_session: Session
):
    institution, admin, teacher, inactive = setup_users(db_session)

    response = client.get(
        f"/api/v1/users/{teacher.user_id}",
        headers=headers_for(admin)
    )

    assert response.status_code == 200
    assert response.json()["email"] == "users_teacher@example.com"


def test_user_not_found(
    client: TestClient, db_session: Session
):
    institution, admin, teacher, inactive = setup_users(db_session)

    response = client.get(
        "/api/v1/users/999999",
        headers=headers_for(admin)
    )

    assert response.status_code == 404


def test_update_user_email(
    client: TestClient, db_session: Session
):
    institution, admin, teacher, inactive = setup_users(db_session)

    response = client.patch(
        f"/api/v1/users/{teacher.user_id}",
        headers=headers_for(admin),
        json={"email": "updated_teacher@example.com"}
    )

    assert response.status_code == 200
    assert response.json()["email"] == "updated_teacher@example.com"


def test_duplicate_email_update(
    client: TestClient, db_session: Session
):
    institution, admin, teacher, inactive = setup_users(db_session)

    response = client.patch(
        f"/api/v1/users/{teacher.user_id}",
        headers=headers_for(admin),
        json={"email": "users_admin@example.com"}
    )

    assert response.status_code == 409


def test_deactivate_user(
    client: TestClient, db_session: Session
):
    institution, admin, teacher, inactive = setup_users(db_session)

    response = client.patch(
        f"/api/v1/users/{teacher.user_id}/deactivate",
        headers=headers_for(admin)
    )

    assert response.status_code == 200
    assert response.json()["is_active"] is False


def test_admin_cannot_deactivate_self(
    client: TestClient, db_session: Session
):
    institution, admin, teacher, inactive = setup_users(db_session)

    response = client.patch(
        f"/api/v1/users/{admin.user_id}/deactivate",
        headers=headers_for(admin)
    )

    assert response.status_code == 400


def test_user_update_requires_fields(
    client: TestClient, db_session: Session
):
    institution, admin, teacher, inactive = setup_users(db_session)

    response = client.patch(
        f"/api/v1/users/{teacher.user_id}",
        headers=headers_for(admin),
        json={}
    )

    assert response.status_code == 422
