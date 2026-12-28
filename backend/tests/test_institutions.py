
def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_get_institutions(client):
    response = client.get("/api/v1/institutions/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_institution(client):
    payload = {
        "institution_name": "Test University",
        "institution_code": "TEST001"
    }

    response = client.post("/api/v1/institutions/", json=payload)

    assert response.status_code in (200, 201)
    data = response.json()
    assert data["institution_name"] == "Test University"
    assert data["institution_code"] == "TEST001"
    assert "institution_id" in data


def test_get_nonexistent_institution(client):
    response = client.get("/api/v1/institutions/999999")

    assert response.status_code == 404


def test_update_institution(client):
    create_payload = {
        "institution_name": "Update Test University",
        "institution_code": "UPD001"
    }

    create_response = client.post(
        "/api/v1/institutions/",
        json=create_payload
    )

    institution_id = create_response.json()["institution_id"]

    update_response = client.patch(
        f"/api/v1/institutions/{institution_id}",
        json={"institution_name": "Updated University"}
    )

    assert update_response.status_code == 200
    assert update_response.json()["institution_name"] == "Updated University"


def test_deactivate_institution(client):
    create_payload = {
        "institution_name": "Deactivate Test University",
        "institution_code": "DEC001"
    }

    create_response = client.post(
        "/api/v1/institutions/",
        json=create_payload
    )

    institution_id = create_response.json()["institution_id"]

    response = client.patch(
        f"/api/v1/institutions/{institution_id}/deactivate"
    )

    assert response.status_code == 200
