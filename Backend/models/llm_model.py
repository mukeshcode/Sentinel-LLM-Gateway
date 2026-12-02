# models/llm_model.py
from datetime import datetime, timezone
from typing import Literal, Optional
from pydantic import BaseModel, ConfigDict, Field

def _now():
    return datetime.now(timezone.utc)

class LLMModel(BaseModel):
    model_config = ConfigDict(extra="allow")  # New fields added later won't break reads

    name: str                                   # Provider tag, e.g. llama3.2:1b (unique)
    provider: Literal["ollama", "openai", "fake"]
    tier: Literal["cheap", "strong"]
    priority: int = 0                           # Lower = tried first within a tier

    # Capability metadata (hand-declared)
    parameter_count_b: Optional[float] = None
    context_window: Optional[int] = None
    supports_json: bool = False
    max_complexity: int = Field(1, ge=1, le=5)  # Highest prompt complexity it should handle

    # Cost (0 for local Ollama)
    cost_per_1k_input: float = 0.0
    cost_per_1k_output: float = 0.0

    # Measured (written from telemetry)
    avg_latency_ms: Optional[float] = None
    escalation_rate: Optional[float] = None     # Fraction of answers that failed validation

    # Routing behavior
    escalates_to: Optional[str] = None          # Name of the next model when validation fails
    timeout_seconds: int = 30
    is_active: bool = True

    schema_version: int = 1
    created_at: datetime = Field(default_factory=_now)
    updated_at: datetime = Field(default_factory=_now)