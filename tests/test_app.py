import pytest
import app as app_module


@pytest.fixture
def client(tmp_path, monkeypatch):
    test_db = tmp_path / "test_students.db"

    monkeypatch.setattr(
        app_module,
        "DATABASE",
        str(test_db)
    )

    app_module.initialize_database()

    app_module.app.config["TESTING"] = True

    with app_module.app.test_client() as client:
        yield client


def test_homepage(client):
    response = client.get("/")
    assert response.status_code == 200


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200

    data = response.get_json()
    assert data["status"] == "healthy"


def test_add_student(client):
    response = client.post("/add", data={
        "name": "Manoj",
        "usn": "CS168",
        "department": "CSE"
    })

    assert response.status_code == 302


def test_duplicate_student(client):
    data = {
        "name": "Manoj",
        "usn": "CS168",
        "department": "CSE"
    }

    client.post("/add", data=data)
    response = client.post("/add", data=data)

    assert response.status_code == 409


def test_delete_student(client):
    client.post("/add", data={
        "name": "Manoj",
        "usn": "CS168",
        "department": "CSE"
    })

    response = client.post("/delete/CS168")

    assert response.status_code == 302


def test_search_student(client):
    client.post("/add", data={
        "name": "Manoj",
        "usn": "CS168",
        "department": "CSE"
    })

    response = client.get("/?search=Manoj")

    assert response.status_code == 200
    assert b"Manoj" in response.data