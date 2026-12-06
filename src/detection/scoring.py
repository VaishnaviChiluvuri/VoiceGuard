SEVERITY_POINTS = {
    "CRITICAL": 75,
    "HIGH": 40,
    "MEDIUM": 20,
    "LOW": 5
}


def calculate_risk(violations):
    score = sum(
        SEVERITY_POINTS.get(violation.severity, 0)
        for violation in violations
    )

    score = min(score, 100)

    if score >= 75:
        level = "CRITICAL"
    elif score >= 40:
        level = "HIGH"
    elif score >= 20:
        level = "MEDIUM"
    elif score > 0:
        level = "LOW"
    else:
        level = "SAFE"

    return {
        "risk_score": score,
        "risk_level": level
    }