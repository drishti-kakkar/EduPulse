
def create_test_department(client, institution_code="PROGINST001"):
    institution_response = client.post(
        "/api/v1/institutions/",
        json={
            "institution_name": "Program Test University",
            "institution_code": institution_code
        }
    )

    assert institution_response.status_code == 201
    institution_id = institution_response.json()["institution_id"]

    department_response = client.post(
        "/api/v1/departments/",
        json={
            "institution_id": institution_id,
            "department_name": "Information Technology",
            "department_code": "IT"
        }
    )

    assert department_response.status_code == 201

    return institution_id, department_response.json()["department_id"]


def test_create_program(client):
    institution_id, department_id = create_test_department(client)

    response = client.post(
        "/api/v1/programs/",
        json={
            "institution_id": institution_id,
            "department_id": department_id,
            "program_name": "BTech Information Technology",
            "program_code": "BIT",
            "duration_years": 4
        }
    )

    assert response.status_code == 201
    assert response.json()["program_name"] == "BTech Information Technology"
    assert response.json()["duration_years"] == 4


def test_get_programs(client):
    response = client.get("/api/v1/programs/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_program_by_id(client):
    institution_id, department_id = create_test_department(client)

    create_response = client.post(
        "/api/v1/programs/",
        json={
            "institution_id": institution_id,
            "department_id": department_id,
            "program_name": "BTech Computer Engineering",
            "program_code": "BCE",
            "duration_years": 4
        }
    )

    assert create_response.status_code == 201
    program_id = create_response.json()["program_id"]

    response = client.get(f"/api/v1/programs/{program_id}")

    assert response.status_code == 200
    assert response.json()["program_id"] == program_id


def test_update_program(client):
    institution_id, department_id = create_test_department(client)

    create_response = client.post(
        "/api/v1/programs/",
        json={
            "institution_id": institution_id,
            "department_id": department_id,
            "program_name": "BTech IT",
            "program_code": "BIT",
            "duration_years": 4
        }
    )

    program_id = create_response.json()["program_id"]

    response = client.patch(
        f"/api/v1/programs/{program_id}",
        json={
            "program_name": "BTech Information Technology",
            "duration_years": 4
        }
    )

    assert response.status_code == 200
    assert response.json()["program_name"] == "BTech Information Technology"


def test_deactivate_program(client):
    institution_id, department_id = create_test_department(client)

    create_response = client.post(
        "/api/v1/programs/",
        json={
            "institution_id": institution_id,
            "department_id": department_id,
            "program_name": "BTech Electronics",
            "program_code": "BTE",
            "duration_years": 4
        }
    )

    program_id = create_response.json()["program_id"]

    response = client.patch(
        f"/api/v1/programs/{program_id}/deactivate"
    )

    assert response.status_code == 200
    assert response.json()["is_active"] is False


def test_duplicate_program_code(client):
    institution_id, department_id = create_test_department(client)

    payload = {
        "institution_id": institution_id,
        "department_id": department_id,
        "program_name": "BTech IT",
        "program_code": "BIT",
        "duration_years": 4
    }

    first = client.post("/api/v1/programs/", json=payload)

    second = client.post(
        "/api/v1/programs/",
        json={**payload, "program_name": "BTech Computer Engineering"}
    )

    assert first.status_code == 201
    assert second.status_code == 409


def test_program_with_invalid_department(client):
    institution_id, _ = create_test_department(client)

    response = client.post(
        "/api/v1/programs/",
        json={
            "institution_id": institution_id,
            "department_id": 999999,
            "program_name": "BTech IT",
            "program_code": "BIT",
            "duration_years": 4
        }
    )

    assert response.status_code == 404


def test_get_nonexistent_program(client):
    response = client.get("/api/v1/programs/999999")

    assert response.status_code == 404
