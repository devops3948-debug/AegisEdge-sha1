from pydantic import ValidationError

from aegis_intelligence.models.observations import (
    TelemetryObservation,
    SecurityObservation,
)


def validate_observation(payload: dict):

    event_type = payload.get("event_type")

    schemas = {
        "system_metric": TelemetryObservation,
        "security_event": SecurityObservation,
    }

    schema = schemas.get(event_type)

    if schema is None:
        raise ValueError(
            f"Unsupported event type: {event_type}"
        )

    return schema.model_validate(payload)

