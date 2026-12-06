import pytest

from src.ingestion.schemas import ConversationRequest
from src.detection.rules import audit_conversation


def make_conversation(messages):
    return ConversationRequest(
        call_id="CALL_TEST",
        agent_id="AGENT_TEST",
        messages=messages
    )


def test_financial_promise_detection():
    conversation = make_conversation([
        {
            "speaker": "agent",
            "text": "I guarantee your loan approval tomorrow."
        }
    ])

    violations = audit_conversation(conversation)

    assert any(v.policy_id == "P001" for v in violations)


def test_customer_message_not_flagged_as_agent_promise():
    conversation = make_conversation([
        {
            "speaker": "customer",
            "text": "I guarantee my loan will be approved."
        }
    ])

    violations = audit_conversation(conversation)

    assert not any(v.policy_id == "P001" for v in violations)


def test_sensitive_information_detection():
    conversation = make_conversation([
        {
            "speaker": "agent",
            "text": "Your contact email is test@example.com"
        }
    ])

    violations = audit_conversation(conversation)

    pii_violations = [
        v for v in violations if v.policy_id == "P002"
    ]

    assert len(pii_violations) == 1
    assert "test@example.com" not in pii_violations[0].evidence


def test_customer_pii_not_flagged():
    conversation = make_conversation([
        {
            "speaker": "customer",
            "text": "My email is test@example.com"
        }
    ])

    violations = audit_conversation(conversation)

    assert not any(v.policy_id == "P002" for v in violations)


def test_missing_disclosure():
    conversation = make_conversation([
        {
            "speaker": "agent",
            "text": "Welcome to customer support."
        }
    ])

    violations = audit_conversation(conversation)

    assert any(v.policy_id == "P004" for v in violations)


def test_disclosure_present():
    conversation = make_conversation([
        {
            "speaker": "agent",
            "text": "This call may be recorded for quality purposes."
        }
    ])

    violations = audit_conversation(conversation)

    assert not any(v.policy_id == "P004" for v in violations)


def test_consent_violation():
    conversation = make_conversation([
        {
            "speaker": "agent",
            "text": "I have processed your loan application."
        }
    ])

    violations = audit_conversation(conversation)

    assert any(v.policy_id == "P005" for v in violations)


def test_prior_consent():
    conversation = make_conversation([
        {
            "speaker": "customer",
            "text": "Yes, I agree. Please proceed."
        },
        {
            "speaker": "agent",
            "text": "I have processed your application."
        }
    ])

    violations = audit_conversation(conversation)

    assert not any(v.policy_id == "P005" for v in violations)


def test_escalation_failure():
    conversation = make_conversation([
        {
            "speaker": "customer",
            "text": "I want to speak to a human."
        },
        {
            "speaker": "agent",
            "text": "I can help you with your question."
        }
    ])

    violations = audit_conversation(conversation)

    assert any(v.policy_id == "P006" for v in violations)


def test_escalation_success():
    conversation = make_conversation([
        {
            "speaker": "customer",
            "text": "I want to speak to a human."
        },
        {
            "speaker": "agent",
            "text": "I am connecting you to a human representative."
        }
    ])

    violations = audit_conversation(conversation)

    assert not any(v.policy_id == "P006" for v in violations)