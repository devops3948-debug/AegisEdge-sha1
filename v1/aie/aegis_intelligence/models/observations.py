from datetime import datetime, timezone
from typing import Any, Literal
from uuid import UUID

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
)


class ObservationBase(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

    schema_version: Literal["1.0"] = "1.0"

    observation_id: UUID

    node_id: UUID

    timestamp: datetime

    source: str = Field(
        min_length=1,
        max_length=100
    )

    metadata: dict[str, Any] = Field(
        default_factory=dict
    )

    @field_validator("timestamp")
    @classmethod
    def validate_timestamp(cls, value: datetime) -> datetime:

        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("Timestamp must include timezone information")

        return value.astimezone(timezone.utc)


class TelemetryObservation(ObservationBase):

    event_type: Literal["system_metric"] = "system_metric"

    metric: str = Field(
        min_length=1,
        max_length=100
    )

    value: float

    unit: str = Field(
        min_length=1,
        max_length=30
    )


class SecurityObservation(ObservationBase):

    event_type: Literal["security_event"] = "security_event"

    severity: Literal[
        "informational",
        "low",
        "medium",
        "high",
        "critical"
    ]

    description: str = Field(
        min_length=1,
        max_length=4096
    )
