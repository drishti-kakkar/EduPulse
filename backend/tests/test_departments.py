
def create_test_institution(client, code="DEPTINST001"):
    response = client.post(
        "/api/v1/institutions/",
        json={
            "institution_name": "Department Test University",
            "institution_code": code
        }
    )

    assert response.status_code == 201
    return response.json()["institution_id"]


def test_create_department(client):
    institution_id = create_test_institution(client)

    response = client.post(
        "/api/v1/departments/",
        json={
            "institution_id": institution_id,
            "department_name": "Computer Engineering",
            "department_code": "CE"
        }
    )

    assert response.status_code == 201
    assert response.json()["department_name"] == "Computer Engineering"
    assert response.json()["department_code"] == "CE"


def test_get_departments(client):
    response = client.get("/api/v1/departments/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_department_by_id(client):
    institution_id = create_test_institution(client)

    create_response = client.post(
        "/api/v1/departments/",
        json={
            "institution_id": institution_id,
            "department_name": "Information Technology",
            "department_code": "IT"
        }
    )

    department_id = create_response.json()["department_id"]

    response = client.get(
        f"/api/v1/departments/{department_id}"
    )

    assert response.status_code == 200
    assert response.json()["department_id"] == department_id


def test_update_department(client):
    institution_id = create_test_institution(client)

    create_response = client.post(
        "/api/v1/departments/",
        json={
            "institution_id": institution_id,
            "department_name": "Computer Engineering",
            "department_code": "CE"
        }
    )

    department_id = create_response.json()["department_id"]

    response = client.patch(
        f"/api/v1/departments/{department_id}",
        json={"department_name": "Computer Science"}
    )

    assert response.status_code == 200
    assert response.json()["department_name"] == "Computer Science"


def test_deactivate_department(client):
    institution_id = create_test_institution(client)

    create_response = client.post(
        "/api/v1/departments/",
        json={
            "institution_id": institution_id,
            "department_name": "Electronics",
            "department_code": "EXTC"
        }
    )

    department_id = create_response.json()["department_id"]

    response = client.patch(
        f"/api/v1/departments/{department_id}/deactivate"
    )

    assert response.status_code == 200
    assert response.json()["is_active"] is False


def test_duplicate_department_code(client):
    institution_id = create_test_institution(client)

    payload = {
        "institution_id": institution_id,
        "department_name": "Computer Engineering",
        "department_code": "CE"
    }

    first_response = client.post(
        "/api/v1/departments/",
        json=payload
    )

    second_response = client.post(
        "/api/v1/departments/",
        json={
            **payload,
            "department_name": "Computer Science"
        }
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409


def test_department_with_invalid_institution(client):
    response = client.post(
        "/api/v1/departments/",
        json={
            "institution_id": 999999,
            "department_name": "Computer Engineering",
            "department_code": "CE"
        }
    )

    assert response.status_code == 404


def test_get_nonexistent_department(client):
    response = client.get("/api/v1/departments/999999")

    assert response.status_code == 404
