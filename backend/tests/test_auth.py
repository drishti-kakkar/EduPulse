
from fastapi.testclient import TestClient

from sqlalchemy.orm import Session

from models.institution import Institution
from models.student import Student
from models.teacher import Teacher
from models.user import User

from core.security import hash_password, create_access_token


def setup_auth_records(db: Session):
    institution = Institution(
        institution_name="Auth Test Institution",
        institution_code="AUTHTEST",
        is_active=True
    )

    db.add(institution)
    db.flush()

    student = Student(
        institution_id=institution.institution_id,
        student_code="STU001",
        first_name="Test",
        last_name="Student",
        email="student@example.com",
        is_active=True
    )

    teacher = Teacher(
        institution_id=institution.institution_id,
        employee_code="TEA001",
        first_name="Test",
        last_name="Teacher",
        email="teacher@example.com"
    )

    admin = User(
        institution_id=institution.institution_id,
        email="admin@example.com",
        password_hash=hash_password("AdminPass123"),
        role="admin"
    )

    db.add_all([student, teacher, admin])
    db.commit()

    return institution, student, teacher, admin


def get_admin_headers(admin):
    token = create_access_token({
        "sub": str(admin.user_id)
    })

    return {"Authorization": f"Bearer {token}"}


def test_student_registration_success(client: TestClient, db_session: Session):
    institution, student, teacher, admin = setup_auth_records(db_session)

    response = client.post(
        "/api/v1/auth/register",
        headers=get_admin_headers(admin),
        json={
            "institution_id": institution.institution_id,
            "email": "newstudent@example.com",
            "password": "StudentPass123",
            "role": "student",
            "student_id": student.student_id
        }
    )

    assert response.status_code == 201
    assert response.json()["email"] == "newstudent@example.com"
    assert response.json()["role"] == "student"
    assert response.json()["student_id"] == student.student_id
    assert "password_hash" not in response.json()


def test_teacher_registration_success(client: TestClient, db_session: Session):
    institution, student, teacher, admin = setup_auth_records(db_session)

    response = client.post(
        "/api/v1/auth/register",
        headers=get_admin_headers(admin),
        json={
            "institution_id": institution.institution_id,
            "email": "newteacher@example.com",
            "password": "TeacherPass123",
            "role": "teacher",
            "teacher_id": teacher.teacher_id
        }
    )

    assert response.status_code == 201
    assert response.json()["role"] == "teacher"
    assert response.json()["teacher_id"] == teacher.teacher_id


def test_duplicate_email_registration(client: TestClient, db_session: Session):
    institution, student, teacher, admin = setup_auth_records(db_session)

    payload = {
        "institution_id": institution.institution_id,
        "email": "duplicate@example.com",
        "password": "StudentPass123",
        "role": "student",
        "student_id": student.student_id
    }

    headers = get_admin_headers(admin)

    first_response = client.post(
        "/api/v1/auth/register",
        headers=headers,
        json=payload
    )

    second_response = client.post(
        "/api/v1/auth/register",
        headers=headers,
        json=payload
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_invalid_student_identity(client: TestClient, db_session: Session):
    institution, student, teacher, admin = setup_auth_records(db_session)

    response = client.post(
        "/api/v1/auth/register",
        headers=get_admin_headers(admin),
        json={
            "institution_id": institution.institution_id,
            "email": "invalidstudent@example.com",
            "password": "StudentPass123",
            "role": "student",
            "student_id": 999999
        }
    )

    assert response.status_code == 400


def test_non_admin_cannot_register_users(client: TestClient, db_session: Session):
    institution, student, teacher, admin = setup_auth_records(db_session)

    student_user = User(
        institution_id=institution.institution_id,
        email="existingstudent@example.com",
        password_hash=hash_password("StudentPass123"),
        role="student",
        student_id=student.student_id
    )

    db_session.add(student_user)
    db_session.commit()

    response = client.post(
        "/api/v1/auth/register",
        headers=get_admin_headers(student_user),
        json={
            "institution_id": institution.institution_id,
            "email": "anotherstudent@example.com",
            "password": "StudentPass123",
            "role": "student",
            "student_id": student.student_id
        }
    )

    assert response.status_code == 403


def test_successful_login(client: TestClient, db_session: Session):
    institution, student, teacher, admin = setup_auth_records(db_session)

    user = User(
        institution_id=institution.institution_id,
        email="login@example.com",
        password_hash=hash_password("LoginPass123"),
        role="student",
        student_id=student.student_id
    )

    db_session.add(user)
    db_session.commit()

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "login@example.com",
            "password": "LoginPass123"
        }
    )

    assert response.status_code == 200
    assert response.json()["token_type"] == "bearer"
    assert response.json()["access_token"]


def test_invalid_password_login(client: TestClient, db_session: Session):
    institution, student, teacher, admin = setup_auth_records(db_session)

    user = User(
        institution_id=institution.institution_id,
        email="wrongpass@example.com",
        password_hash=hash_password("CorrectPass123"),
        role="student",
        student_id=student.student_id
    )

    db_session.add(user)
    db_session.commit()

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "wrongpass@example.com",
            "password": "WrongPass123"
        }
    )

    assert response.status_code == 401


def test_unauthenticated_user_cannot_access_me(client: TestClient):
    response = client.get("/api/v1/auth/me")

    assert response.status_code == 401


def test_authenticated_user_can_access_me(client: TestClient, db_session: Session):
    institution, student, teacher, admin = setup_auth_records(db_session)

    token = create_access_token({
        "sub": str(admin.user_id)
    })

    response = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200
    assert response.json()["email"] == "admin@example.com"
    assert response.json()["role"] == "admin"


def test_inactive_user_cannot_login(client: TestClient, db_session: Session):
    institution, student, teacher, admin = setup_auth_records(db_session)

    user = User(
        institution_id=institution.institution_id,
        email="inactive@example.com",
        password_hash=hash_password("InactivePass123"),
        role="student",
        student_id=student.student_id,
        is_active=False
    )

    db_session.add(user)
    db_session.commit()

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "inactive@example.com",
            "password": "InactivePass123"
        }
    )

    assert response.status_code == 401

def test_invalid_token_cannot_access_me(client: TestClient):
    response = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": "Bearer invalid.token.value"}
    )

    assert response.status_code == 401

def test_inactive_user_cannot_access_me(client: TestClient, db_session: Session):
    institution, student, teacher, admin = setup_auth_records(db_session)

    user = User(
        institution_id=institution.institution_id,
        email="inactive_access@example.com",
        password_hash=hash_password("InactivePass123"),
        role="student",
        student_id=student.student_id,
        is_active=False
    )

    db_session.add(user)
    db_session.commit()

    token = create_access_token({
        "sub": str(user.user_id)
    })

    response = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 401

def test_teacher_cannot_register_users(client: TestClient, db_session: Session):
    institution, student, teacher, admin = setup_auth_records(db_session)

    teacher_user = User(
        institution_id=institution.institution_id,
        email="existingteacher@example.com",
        password_hash=hash_password("TeacherPass123"),
        role="teacher",
        teacher_id=teacher.teacher_id
    )

    db_session.add(teacher_user)
    db_session.commit()

    response = client.post(
        "/api/v1/auth/register",
        headers=get_admin_headers(teacher_user),
        json={
            "institution_id": institution.institution_id,
            "email": "anotherstudent@example.com",
            "password": "StudentPass123",
            "role": "student",
            "student_id": student.student_id
        }
    )

    assert response.status_code == 403


def test_token_with_invalid_user_id_cannot_access_me(client: TestClient):
    token = create_access_token({"sub": "not-a-valid-user-id"})

    response = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 401