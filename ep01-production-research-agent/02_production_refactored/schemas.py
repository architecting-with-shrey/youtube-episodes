from typing import Literal, Optional
from pydantic import BaseModel, Field


class AgentConfig(BaseModel):
    model: str = "gpt-4o-mini"
    max_steps: int = Field(default=5, ge=1, le=15)
    timeout_seconds: float = 15.0
    max_tokens: int = 600


class AgentStep(BaseModel):
    reasoning: str = Field(description="Brief step-by-step thought process")
    action: Literal["search", "finish"]
    query: Optional[str] = Field(
        default=None, description="Search query if action is search"
    )
    final_answer: Optional[str] = Field(
        default=None, description="Final summary if action is finish"
    )
