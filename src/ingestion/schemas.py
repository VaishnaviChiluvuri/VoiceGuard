from typing import Literal
from pydantic import BaseModel, Field, ConfigDict


class ConversationMessage(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    speaker: Literal["agent", "customer", "system"]
    text: str = Field(min_length=1, max_length=10000)


class ConversationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    call_id: str = Field(min_length=1, max_length=100)
    agent_id: str = Field(min_length=1, max_length=100)

    messages: list[ConversationMessage] = Field(
        min_length=1,
        max_length=1000
    )

class BatchConversationRequest(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    conversations: list[ConversationRequest] = Field(
        min_length=1,
        max_length=100
    )