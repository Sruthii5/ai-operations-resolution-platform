
from fastapi.testclient import TestClient
from fastapi import HTTPException

from app.main import app, llm_service
from app.schemas import IncidentClassification

client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_empty_description():
    response = client.post(
        "/api/incidents/classify",
        json={
            "incident_id": "INC-1",
            "description": "",
        },
    )

    assert response.status_code == 422


def test_missing_incident_id():
    response = client.post(
        "/api/incidents/classify",
        json={
            "description": "Kafka lag increased",
        },
    )

    assert response.status_code == 422


def test_successful_classification(monkeypatch):
    async def fake_classify(incident):
        return IncidentClassification(
            category="STREAMING",
            severity="HIGH",
            requires_investigation=True,
            reason="Kafka consumer lag",
        )

    monkeypatch.setattr(
        llm_service, "classify", fake_classify
    )

    response = client.post(
        "/api/incidents/classify",
        json={
            "incident_id": "INC-2",
            "description": "Kafka consumer lag",
        },
    )

    assert response.status_code == 200
    assert response.json()["category"] == "STREAMING"


def test_provider_failure(monkeypatch):
    async def fake_failure(incident):
        raise HTTPException(
            status_code=503,
            detail="LLM provider unavailable",
        )

    monkeypatch.setattr(
        llm_service, "classify", fake_failure
    )

    response = client.post(
        "/api/incidents/classify",
        json={
            "incident_id": "INC-3",
            "description": "Database unavailable",
        },
    )

    assert response.status_code == 503
