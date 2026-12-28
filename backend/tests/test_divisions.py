
def create_test_semester(client, institution_code="DIVINST001"):
    institution = client.post(
        "/api/v1/institutions/",
        json={
            "institution_name": "Division Test University",
            "institution_code": institution_code
        }
    )
    assert institution.status_code == 201
    institution_id = institution.json()["institution_id"]

    department = client.post(
        "/api/v1/departments/",
        json={
            "institution_id": institution_id,
            "department_name": "Information Technology",
            "department_code": "IT"
        }
    )
    assert department.status_code == 201

    program = client.post(
        "/api/v1/programs/",
        json={
            "institution_id": institution_id,
            "department_id": department.json()["department_id"],
            "program_name": "BTech Information Technology",
            "program_code": "BIT",
            "duration_years": 4
        }
    )
    assert program.status_code == 201

    academic_year = client.post(
        "/api/v1/academic-years/",
        json={
            "program_id": program.json()["program_id"],
            "year_number": 1,
            "year_name": "First Year"
        }
    )
    assert academic_year.status_code == 201

    semester = client.post(
        "/api/v1/semesters/",
        json={
            "academic_year_id": academic_year.json()["academic_year_id"],
            "semester_number": 1,
            "semester_name": "Semester 1"
        }
    )
    assert semester.status_code == 201

    return semester.json()["semester_id"]


def create_division(client, semester_id, name="Division A", code="A"):
    return client.post(
        "/api/v1/divisions/",
        json={
            "semester_id": semester_id,
            "division_name": name,
            "division_code": code
        }
    )


def test_create_division(client):
    semester_id = create_test_semester(client)

    response = create_division(client, semester_id)

    assert response.status_code == 201
    assert response.json()["division_name"] == "Division A"
    assert response.json()["division_code"] == "A"


def test_get_divisions(client):
    response = client.get("/api/v1/divisions/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_division_by_id(client):
    semester_id = create_test_semester(client)
    created = create_division(client, semester_id)
    division_id = created.json()["division_id"]

    response = client.get(f"/api/v1/divisions/{division_id}")

    assert response.status_code == 200
    assert response.json()["division_id"] == division_id


def test_update_division(client):
    semester_id = create_test_semester(client)
    created = create_division(client, semester_id)
    division_id = created.json()["division_id"]

    response = client.patch(
        f"/api/v1/divisions/{division_id}",
        json={"division_name": "Updated Division"}
    )

    assert response.status_code == 200
    assert response.json()["division_name"] == "Updated Division"


def test_duplicate_division_code(client):
    semester_id = create_test_semester(client)

    first = create_division(client, semester_id)
    second = create_division(
        client, semester_id, name="Another Division A"
    )

    assert first.status_code == 201
    assert second.status_code == 409


def test_division_with_invalid_semester(client):
    response = create_division(client, 999999)

    assert response.status_code == 404


def test_get_nonexistent_division(client):
    response = client.get("/api/v1/divisions/999999")

    assert response.status_code == 404


def test_division_with_empty_name(client):
    semester_id = create_test_semester(client)

    response = create_division(
        client, semester_id, name=""
    )

    assert response.status_code == 422


def test_division_with_name_above_limit(client):
    semester_id = create_test_semester(client)

    response = create_division(
        client, semester_id, name="D" * 21
    )

    assert response.status_code == 422


def test_division_with_empty_code(client):
    semester_id = create_test_semester(client)

    response = create_division(
        client, semester_id, code=""
    )

    assert response.status_code == 422


def test_division_with_code_above_limit(client):
    semester_id = create_test_semester(client)

    response = create_division(
        client, semester_id, code="A" * 31
    )

    assert response.status_code == 422


def test_division_update_with_null_name(client):
    semester_id = create_test_semester(client)
    created = create_division(client, semester_id)
    division_id = created.json()["division_id"]

    response = client.patch(
        f"/api/v1/divisions/{division_id}",
        json={"division_name": None}
    )

    assert response.status_code == 422


def test_division_update_with_empty_payload(client):
    semester_id = create_test_semester(client)
    created = create_division(client, semester_id)
    division_id = created.json()["division_id"]

    response = client.patch(
        f"/api/v1/divisions/{division_id}",
        json={}
    )

    assert response.status_code == 422


def test_duplicate_division_code_on_update(client):
    semester_id = create_test_semester(client)

    create_division(client, semester_id, code="A")
    second = create_division(
        client, semester_id, name="Division B", code="B"
    )

    division_id = second.json()["division_id"]

    response = client.patch(
        f"/api/v1/divisions/{division_id}",
        json={"division_code": "A"}
    )

    assert response.status_code == 409
