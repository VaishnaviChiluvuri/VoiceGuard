from types import SimpleNamespace

from src.detection.scoring import calculate_risk


def make_violation(severity):
    return SimpleNamespace(severity=severity)


def test_no_violations_is_safe():
    result = calculate_risk([])
    assert result == {"risk_score": 0, "risk_level": "SAFE"}


def test_critical_violation():
    result = calculate_risk([make_violation("CRITICAL")])
    assert result == {"risk_score": 75, "risk_level": "CRITICAL"}


def test_high_violation():
    result = calculate_risk([make_violation("HIGH")])
    assert result == {"risk_score": 40, "risk_level": "HIGH"}


def test_multiple_violations_are_capped():
    violations = [
        make_violation("CRITICAL"),
        make_violation("HIGH")
    ]
    result = calculate_risk(violations)

    assert result["risk_score"] == 100
    assert result["risk_level"] == "CRITICAL"


def test_medium_violation():
    result = calculate_risk([make_violation("MEDIUM")])
    assert result == {"risk_score": 20, "risk_level": "MEDIUM"}