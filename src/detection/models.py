from dataclasses import dataclass


@dataclass
class Violation:
    policy_id: str
    category: str
    severity: str
    call_id: str
    message_index: int
    speaker: str
    evidence: str
    reason: str

    def to_dict(self):
        return {
            "policy_id": self.policy_id,
            "category": self.category,
            "severity": self.severity,
            "call_id": self.call_id,
            "message_index": self.message_index,
            "speaker": self.speaker,
            "evidence": self.evidence,
            "reason": self.reason
        }