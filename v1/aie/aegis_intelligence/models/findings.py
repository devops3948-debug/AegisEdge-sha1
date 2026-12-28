from datetime import datetime, timezone
from typing import Any, Literal
from uuid import UUID, uuid4

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ConfidenceScore(BaseModel):

    model_config = ConfigDict(extra="forbid")

    score: float = Field(
        ge=0.0,
        le=1.0
    )

    score_type: Literal["estimated_detection_score"] = (
        "estimated_detection_score"
    )

    calibrated: bool = False


class IntelligenceFinding(BaseModel):

    model_config = ConfigDict(extra="forbid")

    schema_version: Literal["1.0"] = "1.0"

    finding_id: UUID = Field(
        default_factory=uuid4
    )

    node_id: UUID

    timestamp: datetime

    category: str = Field(
        min_length=1,
        max_length=100
    )

    severity: Literal[
        "informational",
        "low",
        "medium",
        "high",
        "critical"
    ]

    confidence: ConfidenceScore

    summary: str = Field(
        min_length=1,
        max_length=500
    )

    explanation: str = Field(
        min_length=1,
        max_length=4096
    )

    evidence: list[dict[str, Any]] = Field(
        default_factory=list
    )

    related_events: list[UUID] = Field(
        default_factory=list
    )

    recommended_actions: list[str] = Field(
        default_factory=list
    )

    detection_methods: list[str] = Field(
        min_length=1
    )

    processing_status: Literal[
        "new",
        "reviewed",
        "resolved",
        "dismissed"
    ] = "new"

    @field_validator("timestamp")
    @classmethod
    def validate_timestamp(cls, value: datetime) -> datetime:

        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("Timestamp must include timezone information")

        return value.astimezone(timezone.utc)
