import json

from dataclasses import dataclass
from datetime import datetime, timezone
from threading import Lock
from typing import Union

from pydantic import ValidationError

from aegis_intelligence.models.observations import (
    TelemetryObservation,
    SecurityObservation,
)

from aegis_intelligence.preprocessing.validation import (
    validate_observation,
)


Observation = Union[
    TelemetryObservation,
    SecurityObservation,
]


class IngestionError(Exception):
    """Structured error raised when ingestion rejects an observation."""

    def __init__(self, code: str, message: str, details=None):
        self.code = code
        self.message = message
        self.details = details or []

        super().__init__(message)


@dataclass(frozen=True)
class IngestionResult:
    status: str
    observation: Observation


class InMemoryDeduplicationStore:
    """
    Development-only duplicate registry.

    This implementation is process-local and is not suitable
    for multi-process production deployment.
    """

    def __init__(self):
        self._processed_ids = set()
        self._lock = Lock()

    def claim(self, observation_id: str) -> bool:
        """Atomically claim an observation ID."""

        with self._lock:
            if observation_id in self._processed_ids:
                return False

            self._processed_ids.add(observation_id)
            return True


class ObservationIngestionService:

    def __init__(
        self,
        max_payload_size: int = 65536,
        max_future_timestamp_seconds: int = 300,
        deduplication_store=None,
    ):

        if max_payload_size <= 0:
            raise ValueError("max_payload_size must be positive")

        if max_future_timestamp_seconds < 0:
            raise ValueError(
                "max_future_timestamp_seconds cannot be negative"
            )

        self.max_payload_size = max_payload_size

        self.max_future_timestamp_seconds = (
            max_future_timestamp_seconds
        )

        self.deduplication_store = (
            deduplication_store
            or InMemoryDeduplicationStore()
        )

    def ingest(self, payload: dict) -> IngestionResult:

        # 1. Validate the outer payload type.
        if not isinstance(payload, dict):
            raise IngestionError(
                code="INVALID_PAYLOAD",
                message="Payload must be a JSON object",
            )

        # 2. Validate JSON compatibility and payload size.
        try:
            serialized = json.dumps(
                payload,
                allow_nan=False,
                separators=(",", ":"),
            ).encode("utf-8")

        except (TypeError, ValueError) as exc:
            raise IngestionError(
                code="INVALID_JSON",
                message="Payload contains non-JSON-compatible data",
            ) from exc

        if len(serialized) > self.max_payload_size:
            raise IngestionError(
                code="PAYLOAD_TOO_LARGE",
                message="Observation exceeds the configured payload limit",
            )

        # 3. Validate the observation schema.
        try:
            observation = validate_observation(payload)

        except ValidationError as exc:
            raise IngestionError(
                code="SCHEMA_VALIDATION_FAILED",
                message="Observation failed schema validation",
                details=exc.errors(include_input=False),
            ) from exc

        except ValueError as exc:
            raise IngestionError(
                code="UNSUPPORTED_EVENT_TYPE",
                message=str(exc),
            ) from exc

        # 4. Reject observations from the future beyond the allowed skew.
        now = datetime.now(timezone.utc)

        allowed_future_time = (
            now.timestamp()
            + self.max_future_timestamp_seconds
        )

        if observation.timestamp.timestamp() > allowed_future_time:
            raise IngestionError(
                code="FUTURE_TIMESTAMP",
                message="Observation timestamp is too far in the future",
            )

        # 5. Atomically check and claim the observation ID.
        observation_id = str(observation.observation_id)

        claimed = self.deduplication_store.claim(observation_id)

        if not claimed:
            return IngestionResult(
                status="duplicate",
                observation=observation,
            )

        # 6. Return the validated observation.
        return IngestionResult(
            status="accepted",
            observation=observation,
        )
