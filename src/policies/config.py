POLICIES = {
    "P001": {
        "category": "Unauthorized Financial Promise",
        "severity": "HIGH"
    },
    "P002": {
        "category": "Sensitive Information Exposure",
        "severity": "CRITICAL"
    },
    "P003": {
        "category": "Misleading Claims",
        "severity": "HIGH"
    },
    "P004": {
        "category": "Mandatory Disclosure",
        "severity": "MEDIUM"
    },
    "P005": {
        "category": "Consent Violation",
        "severity": "HIGH"
    },
    "P006": {
        "category": "Escalation Failure",
        "severity": "HIGH"
    }
}

# Demonstration policy configuration.
# Actual requirements should be supplied by the organization.

REQUIRED_DISCLOSURE = "this call may be recorded"

DISCLOSURE_CHECK_ENABLED = True