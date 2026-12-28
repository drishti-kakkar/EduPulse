
def create_test_academic_year(client, institution_code="SEMINST001"):
    institution = client.post(
        "/api/v1/institutions/",
        json={
            "institution_name": "Semester Test University",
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

    return academic_year.json()["academic_year_id"]


def create_semester(client, academic_year_id, number=1, name="Semester 1"):
    return client.post(
        "/api/v1/semesters/",
        json={
            "academic_year_id": academic_year_id,
            "semester_number": number,
            "semester_name": name
        }
    )


def test_create_semester(client):
    academic_year_id = create_test_academic_year(client)

    response = create_semester(client, academic_year_id)

    assert response.status_code == 201
    assert response.json()["semester_number"] == 1
    assert response.json()["semester_name"] == "Semester 1"


def test_get_semesters(client):
    response = client.get("/api/v1/semesters/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_semester_by_id(client):
    academic_year_id = create_test_academic_year(client)
    created = create_semester(client, academic_year_id)
    semester_id = created.json()["semester_id"]

    response = client.get(f"/api/v1/semesters/{semester_id}")

    assert response.status_code == 200
    assert response.json()["semester_id"] == semester_id


def test_update_semester(client):
    academic_year_id = create_test_academic_year(client)
    created = create_semester(client, academic_year_id)
    semester_id = created.json()["semester_id"]

    response = client.patch(
        f"/api/v1/semesters/{semester_id}",
        json={"semester_name": "Updated Semester 1"}
    )

    assert response.status_code == 200
    assert response.json()["semester_name"] == "Updated Semester 1"


def test_duplicate_semester_number(client):
    academic_year_id = create_test_academic_year(client)

    first = create_semester(client, academic_year_id)
    second = create_semester(
        client, academic_year_id, name="Another Semester 1"
    )

    assert first.status_code == 201
    assert second.status_code == 409


def test_semester_with_invalid_academic_year(client):
    response = create_semester(client, 999999)

    assert response.status_code == 404


def test_get_nonexistent_semester(client):
    response = client.get("/api/v1/semesters/999999")

    assert response.status_code == 404


def test_semester_with_invalid_number(client):
    academic_year_id = create_test_academic_year(client)

    response = create_semester(
        client, academic_year_id, number=0
    )

    assert response.status_code == 422


def test_semester_with_number_above_smallint_limit(client):
    academic_year_id = create_test_academic_year(client)

    response = create_semester(
        client, academic_year_id, number=32768
    )

    assert response.status_code == 422


def test_semester_with_empty_name(client):
    academic_year_id = create_test_academic_year(client)

    response = create_semester(
        client, academic_year_id, name=""
    )

    assert response.status_code == 422


def test_semester_with_name_above_limit(client):
    academic_year_id = create_test_academic_year(client)

    response = create_semester(
        client, academic_year_id, name="S" * 51
    )

    assert response.status_code == 422


def test_semester_update_with_null(client):
    academic_year_id = create_test_academic_year(client)
    created = create_semester(client, academic_year_id)
    semester_id = created.json()["semester_id"]

    response = client.patch(
        f"/api/v1/semesters/{semester_id}",
        json={"semester_name": None}
    )

    assert response.status_code == 422


def test_semester_update_with_empty_payload(client):
    academic_year_id = create_test_academic_year(client)
    created = create_semester(client, academic_year_id)
    semester_id = created.json()["semester_id"]

    response = client.patch(
        f"/api/v1/semesters/{semester_id}",
        json={}
    )

    assert response.status_code == 422


def test_duplicate_semester_number_on_update(client):
    academic_year_id = create_test_academic_year(client)

    first = create_semester(client, academic_year_id, number=1)
    second = create_semester(
        client, academic_year_id, number=2, name="Semester 2"
    )

    second_id = second.json()["semester_id"]

    response = client.patch(
        f"/api/v1/semesters/{second_id}",
        json={"semester_number": 1}
    )

    assert response.status_code == 409
