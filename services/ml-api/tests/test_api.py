from fastapi.testclient import TestClient

from ml_api.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_invalid_input_is_rejected():
    assert client.post("/text/classify", json={"text": ""}).status_code == 422
    assert client.post("/sales/forecast", json={"days": 1000}).status_code == 422
