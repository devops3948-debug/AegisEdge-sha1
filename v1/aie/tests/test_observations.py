from uuid import uuid4

import pytest
from pydantic import ValidationError

from aegis_intelligence.models.observations import (
    TelemetryObservation,
    SecurityObservation,
)

from aegis_intelligence.preprocessing.validation import (
    validate_observation,
)


def test_valid_telemetry_observation():

    payload = {
        "observation_id": str(uuid4()),
        "node_id": str(uuid4()),
        "timestamp": "2026-12-28T09:00:00Z",
        "event_type": "system_metric",
        "source": "node_exporter",
        "metric": "cpu_usage",
        "value": 87.5,
        "unit": "percent",
    }

    result = validate_observation(payload)

    assert isinstance(result, TelemetryObservation)
    assert result.metric == "cpu_usage"
    assert result.value == 87.5


def test_valid_security_observation():

    payload = {
        "observation_id": str(uuid4()),
        "node_id": str(uuid4()),
        "timestamp": "2026-12-28T09:05:00Z",
        "event_type": "security_event",
        "source": "wazuh",
        "severity": "medium",
        "description": "Illustrative security observation",
    }

    result = validate_observation(payload)

    assert isinstance(result, SecurityObservation)


def test_invalid_node_uuid():

    payload = {
        "observation_id": str(uuid4()),
        "node_id": "invalid-node",
        "timestamp": "2026-12-28T09:00:00Z",
        "event_type": "system_metric",
        "source": "node_exporter",
        "metric": "cpu_usage",
        "value": 87.5,
        "unit": "percent",
    }

    with pytest.raises(ValidationError):
        validate_observation(payload)


def test_unsupported_event_type():

    payload = {
        "event_type": "unknown_event"
    }

    with pytest.raises(ValueError):
        validate_observation(payload)


def test_timezone_is_required():

    payload = {
        "observation_id": str(uuid4()),
        "node_id": str(uuid4()),
        "timestamp": "2026-12-28T09:00:00",
        "event_type": "system_metric",
        "source": "node_exporter",
        "metric": "cpu_usage",
        "value": 87.5,
        "unit": "percent",
    }

    with pytest.raises(ValidationError):
        validate_observation(payload)
