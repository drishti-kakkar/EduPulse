from fastapi.testclient import TestClient

from main import app
from services import program_service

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

    data = response.json()

    assert isinstance(data, dict)
    assert "items" in data
    assert "total" in data
    assert "limit" in data
    assert "offset" in data

    assert isinstance(data["items"], list)
    assert data["total"] == 0
    assert data["limit"] == 20
    assert data["offset"] == 0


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
    data = second.json()

    assert data["success"] is False
    assert data["error"] == "CONFLICT"
    assert data["message"] == (
        "Program code already exists in this institution."
    )
    assert data["details"] == []
    assert data["path"] == "/api/v1/programs/"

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

    data = response.json()

    assert data["success"] is False
    assert data["error"] == "NOT_FOUND"
    assert data["message"] == "Program not found."
    assert data["details"] == []
    assert data["path"] == "/api/v1/programs/999999"

def create_program_record(
    client,
    institution_id,
    department_id,
    name,
    code
):
    response = client.post(
        "/api/v1/programs/",
        json={
            "institution_id": institution_id,
            "department_id": department_id,
            "program_name": name,
            "program_code": code,
            "duration_years": 4
        }
    )

    assert response.status_code == 201
    return response.json()

def test_program_pagination(client):
    institution_id, department_id = create_test_department(client)

    for i in range(3):
        create_program_record(
            client, institution_id, department_id,
            f"Program {i}", f"PG{i}"
        )

    response = client.get(
        "/api/v1/programs/?limit=2&offset=1"
    )

    assert response.status_code == 200
    data = response.json()

    assert data["total"] == 3
    assert data["limit"] == 2
    assert data["offset"] == 1
    assert len(data["items"]) == 2


def test_filter_programs_by_institution(client):
    inst1, dept1 = create_test_department(
        client, "FILTERINST001"
    )
    inst2, dept2 = create_test_department(
        client, "FILTERINST002"
    )

    create_program_record(client, inst1, dept1, "IT", "IT1")
    create_program_record(client, inst2, dept2, "CS", "CS1")

    response = client.get(
        f"/api/v1/programs/?institution_id={inst1}"
    )

    data = response.json()

    assert response.status_code == 200
    assert data["total"] == 1
    assert data["items"][0]["institution_id"] == inst1


def test_filter_programs_by_department(client):
    inst, dept1 = create_test_department(
        client, "DEPTFILTER001"
    )

    dept2_response = client.post(
        "/api/v1/departments/",
        json={
            "institution_id": inst,
            "department_name": "Computer Engineering",
            "department_code": "CE"
        }
    )

    assert dept2_response.status_code == 201
    dept2 = dept2_response.json()["department_id"]

    create_program_record(client, inst, dept1, "IT", "IT1")
    create_program_record(client, inst, dept2, "CE", "CE1")

    response = client.get(
        f"/api/v1/programs/?department_id={dept2}"
    )

    data = response.json()

    assert response.status_code == 200
    assert data["total"] == 1
    assert data["items"][0]["department_id"] == dept2


def test_filter_programs_by_active_status(client):
    inst, dept = create_test_department(
        client, "ACTIVEFILTER001"
    )

    program1 = create_program_record(
        client, inst, dept, "Active Program", "ACT1"
    )
    program2 = create_program_record(
        client, inst, dept, "Inactive Program", "INACT1"
    )

    client.patch(
        f"/api/v1/programs/{program2['program_id']}/deactivate"
    )

    response = client.get(
        "/api/v1/programs/?is_active=false"
    )

    data = response.json()

    assert response.status_code == 200
    assert data["total"] == 1
    assert data["items"][0]["program_id"] == program2["program_id"]

    active_response = client.get(
        "/api/v1/programs/?is_active=true"
    )

    assert active_response.json()["total"] == 1
    assert active_response.json()["items"][0]["program_id"] == program1["program_id"]


def test_search_programs_case_insensitive(client):
    inst, dept = create_test_department(
        client, "SEARCHFILTER001"
    )

    create_program_record(
        client, inst, dept,
        "BTech Information Technology", "BIT"
    )

    name_response = client.get(
        "/api/v1/programs/?search=information"
    )

    code_response = client.get(
        "/api/v1/programs/?search=bit"
    )

    assert name_response.status_code == 200
    assert name_response.json()["total"] == 1

    assert code_response.status_code == 200
    assert code_response.json()["total"] == 1


def test_combined_program_filters(client):
    inst, dept = create_test_department(
        client, "COMBINEDFILTER001"
    )

    create_program_record(
        client, inst, dept, "Data Science", "DS1"
    )
    create_program_record(
        client, inst, dept, "Computer Engineering", "CE1"
    )

    response = client.get(
        f"/api/v1/programs/?institution_id={inst}"
        f"&department_id={dept}&is_active=true&search=data"
    )

    data = response.json()

    assert response.status_code == 200
    assert data["total"] == 1
    assert data["items"][0]["program_name"] == "Data Science"


def test_program_search_no_results(client):
    response = client.get(
        "/api/v1/programs/?search=nonexistent"
    )

    assert response.status_code == 200
    assert response.json()["total"] == 0
    assert response.json()["items"] == []


def test_program_pagination_validation(client):
    invalid_urls = [
        "/api/v1/programs/?limit=0",
        "/api/v1/programs/?limit=101",
        "/api/v1/programs/?offset=-1",
        "/api/v1/programs/?institution_id=0",
        "/api/v1/programs/?department_id=-1",
        "/api/v1/programs/?search="
    ]

    for url in invalid_urls:
        response = client.get(url)

        assert response.status_code == 422, url

        data = response.json()

        assert data["success"] is False
        assert data["error"] == "VALIDATION_ERROR"
        assert data["message"] == "Request validation failed."
        assert isinstance(data["details"], list)
        assert len(data["details"]) > 0
        assert data["path"] == "/api/v1/programs/"

def test_program_request_body_validation(client):
    invalid_payloads = [
        {
            "institution_id": 1,
            "department_id": 1,
            "program_name": "BTech IT",
            "program_code": "BIT"
        },
        {
            "institution_id": 1,
            "department_id": 1,
            "program_name": "BTech IT",
            "program_code": "BIT",
            "duration_years": 0
        }
    ]

    for payload in invalid_payloads:
        response = client.post(
            "/api/v1/programs/",
            json=payload
        )

        assert response.status_code == 422

        data = response.json()

        assert data["success"] is False
        assert data["error"] == "VALIDATION_ERROR"
        assert data["message"] == "Request validation failed."
        assert data["path"] == "/api/v1/programs/"
        assert len(data["details"]) > 0
        assert any(
            detail["field"] == "body.duration_years"
            for detail in data["details"]
        )

def test_unexpected_server_error(client, monkeypatch):

    def raise_unexpected_error(**kwargs):
        raise RuntimeError("Sensitive internal database details")

    monkeypatch.setattr(
        program_service,
        "get_all_programs",
        raise_unexpected_error
    )

    with TestClient(
        app,
        raise_server_exceptions=False
    ) as test_client:
        response = test_client.get("/api/v1/programs/")

    assert response.status_code == 500

    data = response.json()

    assert data["success"] is False
    assert data["error"] == "INTERNAL_SERVER_ERROR"
    assert data["message"] == (
        "An unexpected server error occurred."
    )
    assert data["details"] == []
    assert data["path"] == "/api/v1/programs/"
    assert "Sensitive internal database details" not in response.text