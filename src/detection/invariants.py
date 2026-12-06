VALID_SEVERITIES = {"CRITICAL", "HIGH", "MEDIUM", "LOW"}


def validate_audit_invariants(conversation, violations):
    """
    Verify that every generated violation belongs to
    the submitted conversation and references a valid message.
    """

    for violation in violations:

        if violation.call_id != conversation.call_id:
            raise ValueError("Violation call_id does not match conversation")

        if not 0 <= violation.message_index < len(conversation.messages):
            raise ValueError("Violation contains an invalid message index")

        if violation.severity not in VALID_SEVERITIES:
            raise ValueError("Violation contains an invalid severity")

    return True