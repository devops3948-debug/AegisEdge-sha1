from datetime import datetime, timedelta, timezone
from uuid import uuid4

import pytest

from aegis_intelligence.ingestion.observation_ingestion import (
    ObservationIngestionService,
    IngestionError,
)


def create_payload():

    return {
        "observation_id": str(uuid4()),
        "node_id": str(uuid4()),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event_type": "system_metric",
        "source": "node_exporter",
        "metric": "cpu_usage",
        "value": 45.5,
        "unit": "percent",
    }


def test_successful_ingestion():

    service = ObservationIngestionService()

    result = service.ingest(create_payload())

    assert result.status == "accepted"


def test_duplicate_observation():

    service = ObservationIngestionService()

    payload = create_payload()

    first = service.ingest(payload)
    second = service.ingest(payload)

    assert first.status == "accepted"
    assert second.status == "duplicate"


def test_payload_too_large():

    service = ObservationIngestionService(
        max_payload_size=100
    )

    payload = create_payload()

    with pytest.raises(IngestionError) as exc:

        service.ingest(payload)

    assert exc.value.code == "PAYLOAD_TOO_LARGE"


def test_future_timestamp_rejected():

    service = ObservationIngestionService(
        max_future_timestamp_seconds=10
    )

    payload = create_payload()

    future_time = datetime.now(timezone.utc) + timedelta(minutes=10)

    payload["timestamp"] = future_time.isoformat()

    with pytest.raises(IngestionError) as exc:

        service.ingest(payload)

    assert exc.value.code == "FUTURE_TIMESTAMP"


def test_invalid_metric_rejected():

    service = ObservationIngestionService()

    payload = create_payload()

    payload["value"] = float("nan")

    with pytest.raises(IngestionError) as exc:

        service.ingest(payload)

    assert exc.value.code in {
        "INVALID_JSON",
        "SCHEMA_VALIDATION_FAILED",
    }


def test_non_object_payload_rejected():

    service = ObservationIngestionService()

    with pytest.raises(IngestionError) as exc:

        service.ingest(["invalid"])

    assert exc.value.code == "INVALID_PAYLOAD"
