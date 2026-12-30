from fastapi.testclient import TestClient

from app.main import create_app
from app.services.calculator import CalculatorService


client = TestClient(create_app())


def test_service_adds_numbers() -> None:
    assert CalculatorService().add(2, 3) == 5
    assert CalculatorService().add(-2.5, 1) == -1.5


def test_additions_endpoint() -> None:
    response = client.post("/api/v1/additions", json={"a": 2, "b": 3})

    assert response.status_code == 200
    assert response.json() == {"result": 5.0}


def test_additions_rejects_invalid_input() -> None:
    response = client.post("/api/v1/additions", json={"a": "two", "b": 3})

    assert response.status_code == 422


def test_additions_rejects_overflow() -> None:
    response = client.post("/api/v1/additions", json={"a": 1e308, "b": 1e308})

    assert response.status_code == 422
    assert response.json()["detail"] == "The result must be a finite number"
