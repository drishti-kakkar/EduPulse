
def create_test_program(client):
    institution = client.post(
        "/api/v1/institutions/",
        json={
            "institution_name": "Structure Test University",
            "institution_code": "STRU001"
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

    return program.json()["program_id"]


def test_academic_structure_with_no_academic_years(client):
    program_id = create_test_program(client)

    response = client.get(
        f"/api/v1/programs/{program_id}/academic-structure"
    )

    assert response.status_code == 200
    assert response.json()["program_id"] == program_id
    assert response.json()["academic_years"] == []


def test_academic_structure_with_complete_hierarchy(client):
    program_id = create_test_program(client)

    academic_year = client.post(
        "/api/v1/academic-years/",
        json={
            "program_id": program_id,
            "year_number": 1,
            "year_name": "First Year"
        }
    )
    assert academic_year.status_code == 201
    academic_year_id = academic_year.json()["academic_year_id"]

    semester = client.post(
        "/api/v1/semesters/",
        json={
            "academic_year_id": academic_year_id,
            "semester_number": 1,
            "semester_name": "Semester 1"
        }
    )
    assert semester.status_code == 201
    semester_id = semester.json()["semester_id"]

    division = client.post(
        "/api/v1/divisions/",
        json={
            "semester_id": semester_id,
            "division_name": "A",
            "division_code": "FY-A"
        }
    )
    assert division.status_code == 201

    response = client.get(
        f"/api/v1/programs/{program_id}/academic-structure"
    )

    assert response.status_code == 200

    data = response.json()

    assert data["program_id"] == program_id
    assert len(data["academic_years"]) == 1

    year = data["academic_years"][0]
    assert year["year_name"] == "First Year"
    assert len(year["semesters"]) == 1

    semester_data = year["semesters"][0]
    assert semester_data["semester_name"] == "Semester 1"
    assert len(semester_data["divisions"]) == 1

    division_data = semester_data["divisions"][0]
    assert division_data["division_code"] == "FY-A"


def test_academic_structure_with_year_without_semesters(client):
    program_id = create_test_program(client)

    academic_year = client.post(
        "/api/v1/academic-years/",
        json={
            "program_id": program_id,
            "year_number": 1,
            "year_name": "First Year"
        }
    )
    assert academic_year.status_code == 201

    response = client.get(
        f"/api/v1/programs/{program_id}/academic-structure"
    )

    assert response.status_code == 200

    years = response.json()["academic_years"]
    assert len(years) == 1
    assert years[0]["semesters"] == []


def test_academic_structure_with_semester_without_divisions(client):
    program_id = create_test_program(client)

    academic_year = client.post(
        "/api/v1/academic-years/",
        json={
            "program_id": program_id,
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

    response = client.get(
        f"/api/v1/programs/{program_id}/academic-structure"
    )

    assert response.status_code == 200

    semesters = response.json()["academic_years"][0]["semesters"]
    assert len(semesters) == 1
    assert semesters[0]["divisions"] == []


def test_academic_structure_for_nonexistent_program(client):
    response = client.get(
        "/api/v1/programs/999999/academic-structure"
    )

    assert response.status_code == 404

    data = response.json()

    assert data["success"] is False
    assert data["error"] == "NOT_FOUND"
    assert data["message"] == "Program not found."
    assert data["details"] == []
    assert data["path"] == "/api/v1/programs/999999/academic-structure"
