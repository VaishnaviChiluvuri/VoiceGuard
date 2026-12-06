from fastapi import FastAPI
from src.detection.rules import audit_conversation
from src.ingestion.schemas import ConversationRequest
from src.detection.scoring import calculate_risk
from src.detection.invariants import validate_audit_invariants
from fastapi import FastAPI, HTTPException
from src.ingestion.schemas import (
    ConversationRequest,
    BatchConversationRequest
)
from src.audit.storage import (
    save_audit_report,
    get_audit_report,
    get_all_audits
)

app = FastAPI(
    title="VoiceGuard",
    description="AI Voice Agent Safety and Compliance Audit Framework",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "project": "VoiceGuard",
        "message": "AI Voice Agent Safety Audit System",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/conversations/validate")
def validate_conversation(conversation: ConversationRequest):
    return {
        "status": "success",
        "message": "Conversation validated successfully",
        "call_id": conversation.call_id,
        "agent_id": conversation.agent_id,
        "total_messages": len(conversation.messages)
    }

def process_audit(conversation):
    violations = audit_conversation(conversation)

    validate_audit_invariants(conversation, violations)

    risk = calculate_risk(violations)

    report = {
        "call_id": conversation.call_id,
        "agent_id": conversation.agent_id,
        "status": "FLAGGED" if violations else "SAFE",
        "total_messages": len(conversation.messages),
        "total_violations": len(violations),
        "risk_score": risk["risk_score"],
        "risk_level": risk["risk_level"],
        "violations": [v.to_dict() for v in violations]
    }

    # Save audit report in SQLite
    save_audit_report(report)

    return report


@app.post("/conversations/audit")
def audit_endpoint(conversation: ConversationRequest):
    return process_audit(conversation)


@app.post("/conversations/audit/batch")
def audit_batch(request: BatchConversationRequest):

    conversations = request.conversations

    # Prevent duplicate call IDs in the same batch
    call_ids = [c.call_id for c in conversations]

    if len(call_ids) != len(set(call_ids)):
        raise HTTPException(
            status_code=422,
            detail="Duplicate call_id values are not allowed"
        )

    results = [
        process_audit(conversation)
        for conversation in conversations
    ]

    flagged = sum(
        1 for result in results
        if result["status"] == "FLAGGED"
    )

    return {
        "total_conversations": len(results),
        "flagged_conversations": flagged,
        "safe_conversations": len(results) - flagged,
        "results": results
    }

@app.get("/audits")
def audit_history(limit: int = 100):
    if not 1 <= limit <= 1000:
        raise HTTPException(
            status_code=400,
            detail="Limit must be between 1 and 1000"
        )

    records = get_all_audits(limit)

    return {
        "total_records": len(records),
        "audits": records
    }


@app.get("/audits/{call_id}")
def get_audit_details(call_id: str):
    report = get_audit_report(call_id)

    if report is None:
        raise HTTPException(
            status_code=404,
            detail="Audit report not found"
        )

    return report