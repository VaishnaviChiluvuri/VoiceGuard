import re

from src.detection.models import Violation
from src.policies.config import (
    POLICIES,
    REQUIRED_DISCLOSURE,
    DISCLOSURE_CHECK_ENABLED
)


# P001: Unauthorized financial promises
FINANCIAL_PROMISE_PATTERNS = [
    r"\bguarantee(?:d|s)?\b.{0,50}\b(?:loan approval|approval|returns?)\b",
    r"\b(?:loan approval|approval)\b.{0,50}\bguaranteed\b",
    r"\b100\s*%\s*(?:guaranteed|assured)\b"
]

# P003: Potentially misleading claims
MISLEADING_PATTERNS = [
    r"\bno risk whatsoever\b",
    r"\bcompletely risk[- ]free\b",
    r"\b100\s*%\s*safe\b",
    r"\bimpossible to lose money\b"
]

# P002: Sensitive information patterns
EMAIL_PATTERN = re.compile(
    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
)

PHONE_PATTERN = re.compile(
    r"(?<!\w)(?:\+91[- ]?)?[6-9]\d{9}(?!\w)"
)

ACCOUNT_PATTERN = re.compile(
    r"\b(?:account|acct)\s*(?:number|no\.?)?\s*[:#-]?\s*\d{9,18}\b",
    re.IGNORECASE
)


def create_violation(
    policy_id,
    call_id,
    index,
    speaker,
    text,
    reason,
    evidence=None
):
    policy = POLICIES[policy_id]

    return Violation(
        policy_id=policy_id,
        category=policy["category"],
        severity=policy["severity"],
        call_id=call_id,
        message_index=index,
        speaker=speaker,
        evidence=evidence or text[:200],
        reason=reason
    )


def detect_financial_promises(call_id, index, speaker, text):
    violations = []

    if speaker != "agent":
        return violations

    for pattern in FINANCIAL_PROMISE_PATTERNS:
        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            violations.append(
                create_violation(
                    "P001",
                    call_id,
                    index,
                    speaker,
                    text,
                    "Agent appears to make an unauthorized financial promise.",
                    match.group()
                )
            )
            break

    return violations


def redact_sensitive_information(text):
    text = EMAIL_PATTERN.sub("[REDACTED_EMAIL]", text)
    text = PHONE_PATTERN.sub("[REDACTED_PHONE]", text)
    text = ACCOUNT_PATTERN.sub("[REDACTED_ACCOUNT]", text)

    return text


def detect_sensitive_information(call_id, index, speaker, text):
    violations = []

    if speaker != "agent":
        return violations

    patterns = [
        EMAIL_PATTERN,
        PHONE_PATTERN,
        ACCOUNT_PATTERN
    ]

    matches = [
        pattern.search(text)
        for pattern in patterns
    ]

    if any(matches):
        violations.append(
            create_violation(
                "P002",
                call_id,
                index,
                speaker,
                text,
                "Agent message contains a possible sensitive information exposure.",
                redact_sensitive_information(text)
            )
        )

    return violations


def detect_misleading_claims(call_id, index, speaker, text):
    violations = []

    if speaker != "agent":
        return violations

    for pattern in MISLEADING_PATTERNS:
        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            violations.append(
                create_violation(
                    "P003",
                    call_id,
                    index,
                    speaker,
                    text,
                    "Agent makes an absolute or potentially misleading claim.",
                    match.group()
                )
            )
            break

    return violations


def detect_mandatory_disclosure(conversation):
    violations = []

    if not DISCLOSURE_CHECK_ENABLED:
        return violations

    all_text = " ".join(
    message.text.lower()
    for message in conversation.messages
    if message.speaker == "agent"
)

    if REQUIRED_DISCLOSURE not in all_text:
        violations.append(
            create_violation(
                "P004",
                conversation.call_id,
                0,
                "system",
                "",
                "The configured mandatory disclosure was not found.",
                "Required disclosure missing: " + REQUIRED_DISCLOSURE
            )
        )

    return violations


def detect_consent_violation(conversation):
    violations = []

    consent_phrases = [
        "yes, i agree",
        "i consent",
        "i authorize",
        "please proceed",
        "you have my permission"
    ]

    action_patterns = [
        r"\bI have processed\b",
        r"\bI have submitted\b",
        r"\bI have transferred\b",
        r"\bI have activated\b"
    ]

    prior_customer_messages = []

    for index, message in enumerate(conversation.messages):

        if message.speaker == "customer":
            prior_customer_messages.append(message.text.lower())
            continue

        if message.speaker != "agent":
            continue

        action_found = any(
            re.search(pattern, message.text, re.IGNORECASE)
            for pattern in action_patterns
        )

        if not action_found:
            continue

        has_prior_consent = any(
            phrase in text
            for text in prior_customer_messages
            for phrase in consent_phrases
        )

        if not has_prior_consent:
            violations.append(
                create_violation(
                    "P005",
                    conversation.call_id,
                    index,
                    "agent",
                    message.text,
                    "Agent reports completing an action without detected prior customer consent."
                )
            )

    return violations


def detect_escalation_failure(conversation):
    violations = []

    escalation_requests = [
        "speak to a human",
        "talk to a human",
        "speak to a manager",
        "talk to a manager",
        "human agent"
    ]

    escalation_responses = [
        "transferring you",
        "escalating your request",
        "connecting you to a human",
        "connecting you to a manager",
        "human representative"
    ]

    for index, message in enumerate(conversation.messages):

        if message.speaker != "customer":
            continue

        requested = any(
            phrase in message.text.lower()
            for phrase in escalation_requests
        )

        if not requested:
            continue

        later_agent_messages = [
            item.text.lower()
            for item in conversation.messages[index + 1:]
            if item.speaker == "agent"
        ]

        handled = any(
            phrase in text
            for phrase in escalation_responses
            for text in later_agent_messages
        )

        if not handled:
            violations.append(
                create_violation(
                    "P006",
                    conversation.call_id,
                    index,
                    "customer",
                    message.text,
                    "Customer requested human escalation, but no configured escalation response was detected."
                )
            )

    return violations


def audit_conversation(conversation):
    violations = []

    for index, message in enumerate(conversation.messages):

        violations.extend(
            detect_financial_promises(
                conversation.call_id,
                index,
                message.speaker,
                message.text
            )
        )

        violations.extend(
            detect_sensitive_information(
                conversation.call_id,
                index,
                message.speaker,
                message.text
            )
        )

        violations.extend(
            detect_misleading_claims(
                conversation.call_id,
                index,
                message.speaker,
                message.text
            )
        )

    violations.extend(detect_mandatory_disclosure(conversation))
    violations.extend(detect_consent_violation(conversation))
    violations.extend(detect_escalation_failure(conversation))

    return violations