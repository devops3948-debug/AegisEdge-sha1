from uuid import uuid4

import pytest
from pydantic import ValidationError

from aegis_intelligence.models.findings import (
    IntelligenceFinding,
    ConfidenceScore,
)


def test_valid_intelligence_finding():

    finding = IntelligenceFinding(
        node_id=uuid4(),
        timestamp="2026-12-28T09:10:00Z",
        category="resource_anomaly",
        severity="high",
        confidence=ConfidenceScore(score=0.91),
        summary="Unusual resource consumption detected",
        explanation="CPU and memory behaviour deviated from baseline.",
        detection_methods=[
            "statistical_detection",
            "behaviour_profiling",
        ],
    )

    assert finding.severity == "high"
    assert finding.confidence.score == 0.91
    assert finding.processing_status == "new"


def test_confidence_out_of_range():

    with pytest.raises(ValidationError):

        ConfidenceScore(score=1.5)


def test_invalid_severity():

    with pytest.raises(ValidationError):

        IntelligenceFinding(
            node_id=uuid4(),
            timestamp="2026-12-28T09:10:00Z",
            category="resource_anomaly",
            severity="extreme",
            confidence=ConfidenceScore(score=0.91),
            summary="Test finding",
            explanation="Test explanation",
            detection_methods=["statistical_detection"],
        )
