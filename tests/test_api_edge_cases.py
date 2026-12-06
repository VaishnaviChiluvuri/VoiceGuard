
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_duplicate_call_ids_rejected():
    payload = {
        "conversations": [
            {
                "call_id": "DUP_TEST_001",
                "agent_id": "AGENT_01",
                "messages": [
                    {"speaker": "customer", "text": "Hello"}
                ]
            },
            {
                "call_id": "DUP_TEST_001",
                "agent_id": "AGENT_02",
                "messages": [
                    {"speaker": "customer", "text": "Hi"}
                ]
            }
        ]
    }

    response = client.post(
        "/conversations/audit/batch",
        json=payload
    )

    assert response.status_code == 422


def test_empty_messages_rejected():
    payload = {
        "call_id": "EDGE_TEST_001",
        "agent_id": "AGENT_01",
        "messages": []
    }

    response = client.post(
        "/conversations/audit",
        json=payload
    )

    assert response.status_code == 422


def test_invalid_speaker_rejected():
    payload = {
        "call_id": "EDGE_TEST_002",
        "agent_id": "AGENT_01",
        "messages": [
            {
                "speaker": "unknown",
                "text": "Hello"
            }
        ]
    }

    response = client.post(
        "/conversations/audit",
        json=payload
    )

    assert response.status_code == 422
