import pytest
from pydantic import ValidationError

from src.ingestion.schemas import ConversationRequest
from src.ingestion.service import ingest_conversation


def valid_conversation():
    return {
        "call_id": "CALL_001",
        "agent_id": "AGENT_01",
        "messages": [
            {
                "speaker": "agent",
                "text": "Welcome to customer support."
            },
            {
                "speaker": "customer",
                "text": "I need help with my loan."
            }
        ]
    }


def test_valid_conversation():
    result = ingest_conversation(valid_conversation())

    assert result.call_id == "CALL_001"
    assert result.agent_id == "AGENT_01"
    assert len(result.messages) == 2


def test_missing_call_id():
    data = valid_conversation()
    del data["call_id"]

    with pytest.raises(ValidationError):
        ingest_conversation(data)


def test_empty_messages():
    data = valid_conversation()
    data["messages"] = []

    with pytest.raises(ValidationError):
        ingest_conversation(data)


def test_invalid_speaker():
    data = valid_conversation()
    data["messages"][0]["speaker"] = "unknown"

    with pytest.raises(ValidationError):
        ingest_conversation(data)


def test_empty_message_text():
    data = valid_conversation()
    data["messages"][0]["text"] = "   "

    with pytest.raises(ValidationError):
        ingest_conversation(data)


def test_unexpected_field():
    data = valid_conversation()
    data["unexpected"] = "invalid"

    with pytest.raises(ValidationError):
        ingest_conversation(data)