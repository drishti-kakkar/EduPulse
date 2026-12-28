
def create_test_institution(client, code="SESSION001"):
    response = client.post(
        "/api/v1/institutions/",
        json={
            "institution_name": "Academic Session Test University",
            "institution_code": code
        }
    )

    assert response.status_code == 201
    return response.json()["institution_id"]


def create_test_session(client, institution_id, name="2026-27"):
    return client.post(
        "/api/v1/academic-sessions/",
        json={
            "institution_id": institution_id,
            "session_name": name,
            "start_date": "2026-06-01",
            "end_date": "2027-05-31"
        }
    )


def test_create_academic_session(client):
    institution_id = create_test_institution(client)
    response = create_test_session(client, institution_id)

    assert response.status_code == 201
    assert response.json()["session_name"] == "2026-27"


def test_get_academic_sessions(client):
    response = client.get("/api/v1/academic-sessions/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_academic_session_by_id(client):
    institution_id = create_test_institution(client)
    created = create_test_session(client, institution_id)
    session_id = created.json()["session_id"]

    response = client.get(
        f"/api/v1/academic-sessions/{session_id}"
    )

    assert response.status_code == 200
    assert response.json()["session_id"] == session_id


def test_update_academic_session(client):
    institution_id = create_test_institution(client)
    created = create_test_session(client, institution_id)
    session_id = created.json()["session_id"]

    response = client.patch(
        f"/api/v1/academic-sessions/{session_id}",
        json={"session_name": "2026-2027"}
    )

    assert response.status_code == 200
    assert response.json()["session_name"] == "2026-2027"


def test_duplicate_academic_session(client):
    institution_id = create_test_institution(client)

    first = create_test_session(client, institution_id)
    second = create_test_session(client, institution_id)

    assert first.status_code == 201
    assert second.status_code == 409


def test_session_with_invalid_institution(client):
    response = client.post(
        "/api/v1/academic-sessions/",
        json={
            "institution_id": 999999,
            "session_name": "2026-27",
            "start_date": "2026-06-01",
            "end_date": "2027-05-31"
        }
    )

    assert response.status_code == 404


def test_get_nonexistent_academic_session(client):
    response = client.get("/api/v1/academic-sessions/999999")

    assert response.status_code == 404


def test_invalid_session_dates(client):
    institution_id = create_test_institution(client)

    response = client.post(
        "/api/v1/academic-sessions/",
        json={
            "institution_id": institution_id,
            "session_name": "Invalid Session",
            "start_date": "2027-06-01",
            "end_date": "2026-06-01"
        }
    )

    assert response.status_code == 422


def test_academic_session_update_with_null(client):
    institution_id = create_test_institution(client)
    created = create_test_session(client, institution_id)
    session_id = created.json()["session_id"]

    response = client.patch(
        f"/api/v1/academic-sessions/{session_id}",
        json={"session_name": None}
    )

    assert response.status_code == 422


def test_academic_session_update_with_empty_payload(client):
    institution_id = create_test_institution(client)
    created = create_test_session(client, institution_id)
    session_id = created.json()["session_id"]

    response = client.patch(
        f"/api/v1/academic-sessions/{session_id}",
        json={}
    )

    assert response.status_code == 422


def test_duplicate_session_name_on_update(client):
    institution_id = create_test_institution(client)

    first = create_test_session(client, institution_id, "2026-27")
    second = create_test_session(client, institution_id, "2027-28")

    second_id = second.json()["session_id"]

    response = client.patch(
        f"/api/v1/academic-sessions/{second_id}",
        json={"session_name": "2026-27"}
    )

    assert response.status_code == 409


def test_invalid_dates_on_update(client):
    institution_id = create_test_institution(client)
    created = create_test_session(client, institution_id)
    session_id = created.json()["session_id"]

    response = client.patch(
        f"/api/v1/academic-sessions/{session_id}",
        json={"end_date": "2026-05-01"}
    )

    assert response.status_code == 422


def test_deactivate_academic_session(client):
    institution_id = create_test_institution(client)
    created = create_test_session(client, institution_id)
    session_id = created.json()["session_id"]

    response = client.patch(
        f"/api/v1/academic-sessions/{session_id}/deactivate"
    )

    assert response.status_code == 200
    assert response.json()["is_active"] is False
