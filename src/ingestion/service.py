from src.ingestion.schemas import ConversationRequest


def ingest_conversation(data: dict) -> ConversationRequest:
    """
    Validate and normalize an incoming conversation.
    Returns a validated ConversationRequest.
    """
    conversation = ConversationRequest.model_validate(data)

    return conversation