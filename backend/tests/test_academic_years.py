
def create_test_program(client, institution_code="AYINST001"):
    institution_response = client.post(
        "/api/v1/institutions/",
        json={
            "institution_name": "Academic Year Test University",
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
    department_id = department_response.json()["department_id"]

    program_response = client.post(
        "/api/v1/programs/",
        json={
            "institution_id": institution_id,
            "department_id": department_id,
            "program_name": "BTech Information Technology",
            "program_code": "BIT",
            "duration_years": 4
        }
    )

    assert program_response.status_code == 201

    return program_response.json()["program_id"]


def test_create_academic_year(client):
    program_id = create_test_program(client)

    response = client.post(
        "/api/v1/academic-years/",
        json={
            "program_id": program_id,
            "year_number": 1,
            "year_name": "First Year"
        }
    )

    assert response.status_code == 201
    assert response.json()["year_number"] == 1
    assert response.json()["year_name"] == "First Year"


def test_get_academic_years(client):
    response = client.get("/api/v1/academic-years/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_academic_year_by_id(client):
    program_id = create_test_program(client)

    create_response = client.post(
        "/api/v1/academic-years/",
        json={
            "program_id": program_id,
            "year_number": 1,
            "year_name": "First Year"
        }
    )

    academic_year_id = create_response.json()["academic_year_id"]

    response = client.get(
        f"/api/v1/academic-years/{academic_year_id}"
    )

    assert response.status_code == 200
    assert response.json()["academic_year_id"] == academic_year_id


def test_update_academic_year(client):
    program_id = create_test_program(client)

    create_response = client.post(
        "/api/v1/academic-years/",
        json={
            "program_id": program_id,
            "year_number": 1,
            "year_name": "First Year"
        }
    )

    academic_year_id = create_response.json()["academic_year_id"]

    response = client.patch(
        f"/api/v1/academic-years/{academic_year_id}",
        json={"year_name": "First Academic Year"}
    )

    assert response.status_code == 200
    assert response.json()["year_name"] == "First Academic Year"


def test_duplicate_academic_year_number(client):
    program_id = create_test_program(client)

    payload = {
        "program_id": program_id,
        "year_number": 1,
        "year_name": "First Year"
    }

    first = client.post("/api/v1/academic-years/", json=payload)
    second = client.post(
        "/api/v1/academic-years/",
        json={**payload, "year_name": "Another First Year"}
    )

    assert first.status_code == 201
    assert second.status_code == 409


def test_academic_year_with_invalid_program(client):
    response = client.post(
        "/api/v1/academic-years/",
        json={
            "program_id": 999999,
            "year_number": 1,
            "year_name": "First Year"
        }
    )

    assert response.status_code == 404


def test_get_nonexistent_academic_year(client):
    response = client.get("/api/v1/academic-years/999999")

    assert response.status_code == 404


def test_academic_year_update_with_null(client):
    program_id = create_test_program(client)

    create_response = client.post(
        "/api/v1/academic-years/",
        json={
            "program_id": program_id,
            "year_number": 1,
            "year_name": "First Year"
        }
    )

    academic_year_id = create_response.json()["academic_year_id"]

    response = client.patch(
        f"/api/v1/academic-years/{academic_year_id}",
        json={"year_name": None}
    )

    assert response.status_code == 422


def test_academic_year_update_with_empty_payload(client):
    program_id = create_test_program(client)

    create_response = client.post(
        "/api/v1/academic-years/",
        json={
            "program_id": program_id,
            "year_number": 1,
            "year_name": "First Year"
        }
    )

    academic_year_id = create_response.json()["academic_year_id"]

    response = client.patch(
        f"/api/v1/academic-years/{academic_year_id}",
        json={}
    )

    assert response.status_code == 422


def test_duplicate_academic_year_number_on_update(client):
    program_id = create_test_program(client)

    first = client.post(
        "/api/v1/academic-years/",
        json={
            "program_id": program_id,
            "year_number": 1,
            "year_name": "First Year"
        }
    )

    second = client.post(
        "/api/v1/academic-years/",
        json={
            "program_id": program_id,
            "year_number": 2,
            "year_name": "Second Year"
        }
    )

    second_id = second.json()["academic_year_id"]

    response = client.patch(
        f"/api/v1/academic-years/{second_id}",
        json={"year_number": 1}
    )

    assert response.status_code == 409
