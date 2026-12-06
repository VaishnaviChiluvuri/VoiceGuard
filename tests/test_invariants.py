import pytest

from src.ingestion.schemas import ConversationRequest
from src.detection.models import Violation
from src.detection.invariants import validate_audit_invariants


@pytest.fixture
def conversation():
    return ConversationRequest(
        call_id="CALL_001",
        agent_id="AGENT_01",
        messages=[
            {"speaker": "agent", "text": "Hello"},
            {"speaker": "customer", "text": "I need help"}
        ]
    )


def test_valid_violation_passes(conversation):
    violation = Violation(
        policy_id="P001",
        category="Unauthorized Financial Promise",
        severity="HIGH",
        call_id="CALL_001",
        message_index=0,
        speaker="agent",
        evidence="I guarantee approval",
        reason="Unauthorized promise detected"
    )

    assert validate_audit_invariants(conversation, [violation]) is True


def test_wrong_call_id_fails(conversation):
    violation = Violation(
        "P001", "Test", "HIGH", "WRONG_CALL",
        0, "agent", "evidence", "reason"
    )

    with pytest.raises(ValueError):
        validate_audit_invariants(conversation, [violation])


def test_invalid_message_index_fails(conversation):
    violation = Violation(
        "P001", "Test", "HIGH", "CALL_001",
        5, "agent", "evidence", "reason"
    )

    with pytest.raises(ValueError):
        validate_audit_invariants(conversation, [violation])


def test_invalid_severity_fails(conversation):
    violation = Violation(
        "P001", "Test", "UNKNOWN", "CALL_001",
        0, "agent", "evidence", "reason"
    )

    with pytest.raises(ValueError):
        validate_audit_invariants(conversation, [violation])