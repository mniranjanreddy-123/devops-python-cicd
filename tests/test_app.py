from app import app


def test_home():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Welcome to My DevOps CI/CD Project!" in response.data


def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_hello():
    client = app.test_client()
    response = client.get("/hello")

    assert response.status_code == 200
    assert response.json["message"] == "Hello from Python Web Application!"
