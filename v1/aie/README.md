AegisEdge-SHA1
Aegis Intelligence Engine (AIE)
Architecture and Integration Specification

Document Version: 1.0.0
Architecture Status: Initial Proposal
Development Branch: feature/aie-core
Platform Layer: Layer 2 — Event Intelligence and Detection
Implementation Language: Python 3.13
Management Platform: Django + Django REST Framework

1. Introduction

The Aegis Intelligence Engine (AIE) is an independent intelligence subsystem within Layer 2 of the AegisEdge-SHA1 platform.

Its purpose is to transform infrastructure telemetry and security observations into contextual, explainable and evidence-backed intelligence findings.

AIE analyses individual Linux nodes, learns their normal operating behaviour, identifies abnormal activity, correlates related observations and generates structured findings for the central management platform.

AIE is not responsible for executing infrastructure remediation.

All remediation operations must be handled by Layer 3 through explicitly authorized policies and safety guardrails.

1.1 Primary objectives

AIE must:

Accept infrastructure telemetry and security events.
Validate and normalize incoming observations.
Maintain individual node behavioural profiles.
Learn historical resource utilization patterns.
Detect abnormal infrastructure behaviour.
Combine statistical, rule-based and machine-learning detection.
Correlate related infrastructure and security observations.
Generate contextual incidents.
Classify findings by severity and confidence.
Produce explainable findings with supporting evidence.
Expose structured intelligence outputs to Django.
Provide validated recommendations to Layer 3.
1.2 Non-objectives

AIE will not:

Provision Linux infrastructure.
Configure operating systems.
Execute privileged shell commands.
Independently restart services.
Execute Ansible playbooks.
Replace Prometheus or Wazuh.
Replace the Django management platform.
Make autonomous remediation decisions.
2. Overall Platform Architecture

AegisEdge-SHA1 consists of five logical layers.

Layer 0 — Provisioning and Secure Enrollment

Responsibilities:

Debian initialization.
Edge agent installation.
systemd integration.
WireGuard connectivity.
Ansible configuration.
Terraform provisioning.
Lynis security auditing.
Layer 1 — Telemetry and Security Collection

Responsibilities:

Infrastructure metrics.
System events.
Application health observations.
Security events.
File integrity monitoring.
Centralized logging.

Expected technologies:

Prometheus.
Node Exporter.
Wazuh.
Centralized logging.
Layer 2 — Aegis Intelligence Engine

Responsibilities:

Telemetry ingestion.
Data validation.
Behaviour profiling.
Hybrid anomaly detection.
Contextual event correlation.
Incident classification.
Explainability.
Intelligence output generation.
Layer 3 — Automated Response and Self-Healing

Responsibilities:

Policy validation.
Guardrail enforcement.
Authorized remediation.
Ansible execution.
systemd operations.
Recovery verification.
Layer 4 — Central Management

Responsibilities:

Django management platform.
Django REST Framework APIs.
PostgreSQL persistence.
Grafana integration.
Administrative dashboards.
Intelligence presentation.
3. AIE Architectural Design

AIE will initially be implemented as a modular Python monolith.

The modules will have clearly defined responsibilities and interfaces.

The architecture must allow independent testing of intelligence functionality without requiring Django to run.

3.1 Logical architecture

Layer 1 observations

↓

Telemetry and Event Ingestion

↓

Validation and Normalization

↓

Historical Observation Repository

↓

Behaviour Profiling Engine

↓

Hybrid Detection Engine

↓

Contextual Event Correlation

↓

Incident Classification

↓

Explainability Engine

↓

Intelligence Output Interface

↓

Django Management Platform

↓

Layer 3 Controlled Response

3.2 Architectural principles

AIE must follow these principles:

Modularity: Each intelligence responsibility must have a dedicated module.
Separation of concerns: Detection algorithms must not depend on Django.
Explainability: Important findings must contain supporting evidence.
Node awareness: Behavioural baselines must be maintained per node.
Extensibility: New detection algorithms must be addable without rewriting the pipeline.
Testability: Modules must support independent unit and integration testing.
Security: All external observations must be treated as untrusted input.
Versioning: Input and output contracts must be versioned.
Reproducibility: Detection results must be traceable to their input observations and configuration.
Safety: AIE must never independently execute remediation commands.
4. Proposed Project Structure

The initial directory structure is:

text
v1/
├── aie/
│   ├── aegis_intelligence/
│   │   ├── __init__.py
│   │   ├── core/
│   │   │   ├── __init__.py
│   │   │   ├── engine.py
│   │   │   └── config.py
│   │   ├── ingestion/
│   │   │   ├── __init__.py
│   │   │   ├── telemetry_ingestion.py
│   │   │   └── event_ingestion.py
│   │   ├── preprocessing/
│   │   │   ├── __init__.py
│   │   │   ├── validation.py
│   │   │   └── normalization.py
│   │   ├── profiling/
│   │   │   ├── __init__.py
│   │   │   ├── baseline.py
│   │   │   └── behaviour_profiler.py
│   │   ├── detection/
│   │   │   ├── __init__.py
│   │   │   ├── statistical.py
│   │   │   ├── rules.py
│   │   │   └── ml_detector.py
│   │   ├── correlation/
│   │   │   ├── __init__.py
│   │   │   └── event_correlator.py
│   │   ├── classification/
│   │   │   ├── __init__.py
│   │   │   └── incident_classifier.py
│   │   ├── explainability/
│   │   │   ├── __init__.py
│   │   │   └── explanation_engine.py
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── observations.py
│   │   │   └── findings.py
│   │   └── storage/
│   │       ├── __init__.py
│   │       └── repository.py
│   ├── tests/
│   ├── pyproject.toml
│   └── README.md
└── app/
    ├── config/
    ├── infrastructure/
    ├── monitoring/
    ├── security/
    ├── automation/
    └── dashboard/


This structure is provisional and may be refined as implementation requirements become clearer.

The AIE package must not directly import Django models.

5. Module Responsibilities
Module 1 — Telemetry Ingestion

Purpose:

Accept infrastructure observations and security events from Layer 1.

Responsibilities:

Accept documented input schemas.
Validate incoming payload structure.
Preserve source information.
Validate node identifiers.
Validate timestamps.
Reject malformed records.
Support versioned input contracts.
Handle duplicate submissions through idempotency controls.

The ingestion layer must not execute commands or interpret event descriptions as executable instructions.

Module 2 — Preprocessing and Normalization

Purpose:

Prepare validated observations for intelligence processing.

Responsibilities:

Standardize metric names.
Standardize measurement units.
Normalize timestamps to UTC.
Preserve original source information.
Handle missing observations.
Detect duplicate observations.
Prepare time-series observations.
Associate observations with their originating nodes.

Original observations must remain traceable.

Normalization must not silently discard investigation-relevant information.

Module 3 — Behaviour Profiling Engine

Purpose:

Learn individual Linux nodes' normal operating behaviour.

Profile characteristics include:

CPU utilization.
Memory utilization.
Disk utilization.
Network activity.
System load.
Service availability.
Historical resource utilization.
Time-dependent workload patterns.
Relationships between infrastructure metrics.

Expected capabilities:

Per-node baselines.
Rolling statistical profiles.
Historical baseline calculation.
Time-window profiling.
Baseline versioning.
Baseline adaptation.
Cold-start handling.
Minimum sample requirements.

Newly enrolled nodes must be assigned an appropriate cold-start state.

AIE must not treat an insufficiently trained baseline as a reliable representation of normal behaviour.

Module 4 — Hybrid Detection Engine

Purpose:

Identify unusual infrastructure and security behaviour.

A. Statistical detection

Candidate techniques:

Moving averages.
Rolling standard deviation.
Z-score.
Median and median absolute deviation.
Interquartile range.
Rolling deviation analysis.

Robust statistical techniques should be considered when infrastructure telemetry contains outliers.

B. Rule-based detection

Candidate conditions:

Service availability changes.
Resource relationship anomalies.
Repeated service failures.
Persistent abnormal behaviour.
Configurable security-event conditions.

Rules must be configurable and independently testable.

C. Machine-learning detection

Initial candidate:

Isolation Forest.

Potential purpose:

Identify unusual combinations of resource utilization and behavioural characteristics without requiring labelled examples for every anomaly.

ML algorithms must be evaluated against statistical and rule-based approaches.

An ML anomaly score must not automatically be interpreted as a probability.

Module 5 — Contextual Event Correlation

Purpose:

Identify relationships between observations.

Correlation dimensions:

Node identity.
Event type.
Time windows.
Resource relationships.
Observation recurrence.
Historical incident context.

Example:

text
CPU deviation
     +
Memory deviation
     +
Service availability failure
     +
Related security observation
     |
     v
Contextual incident candidate


Correlation does not establish causation.

The system must preserve the original events and explain why they were grouped.

Duplicate incident suppression and incident updates must be supported.

Module 6 — Incident Classification

Purpose:

Assign operational classifications to intelligence findings and incidents.

Classification dimensions:

Severity.
Confidence.
Operational impact.
Persistence.
Recurrence.
Affected node.
Supporting evidence.
Historical context.

Initial severity levels:

Informational.
Low.
Medium.
High.
Critical.

Classification rules must be configurable.

Every classification must have an explanation.

Module 7 — Explainability Engine

Purpose:

Generate understandable intelligence explanations.

Each important finding should explain:

What was observed.
Which node was affected.
What behaviour was expected.
What deviation occurred.
Which detection methods contributed.
Which evidence supports the finding.
Why the severity was assigned.
What the confidence score represents.
What investigation steps are recommended.

Distinguish direct evidence from inferred interpretations.

Module 8 — Intelligence Output Interface

Purpose:

Generate structured findings for the Django platform and future Layer 3 integration.

Responsibilities:

Generate stable finding identifiers.
Validate output schemas.
Preserve supporting evidence.
Include related event references.
Include detection methods.
Include recommendations.
Track processing status.
Support schema versioning.
6. Input Data Contract — Provisional Version 1

Layer 1 is currently under development.

Therefore, these contracts are proposals for coordination, not finalized integration requirements.

The final contract must be reviewed by both developers.

6.1 Infrastructure telemetry

Example:

json
{
    "schema_version": "1.0",
    "observation_id": "obs-001",
    "node_id": "node-001",
    "timestamp": "2026-12-28T09:00:00Z",
    "event_type": "system_metric",
    "source": "node_exporter",
    "metric": "cpu_usage",
    "value": 87.5,
    "unit": "percent",
    "metadata": {
        "hostname": "debian-server-01"
    }
}


Proposed required fields:

schema_version
node_id
timestamp
event_type
source

Metric observations additionally require:

metric
value
unit

observation_id is proposed as an idempotency identifier.

If Layer 1 cannot provide it, AIE will need an explicitly documented alternative duplicate-handling strategy.

6.2 Security observation

Example:

json
{
    "schema_version": "1.0",
    "observation_id": "obs-002",
    "node_id": "node-001",
    "timestamp": "2026-12-28T09:05:00Z",
    "event_type": "security_event",
    "source": "wazuh",
    "severity": "medium",
    "description": "Illustrative security observation",
    "metadata": {}
}


Security event requirements:

Node identity.
Event timestamp.
Source.
Event type.
Security classification or severity where available.
Original description or source event reference.

Original security evidence must be preserved.

6.3 Input validation requirements

AIE must validate:

Schema version.
Required fields.
Node identifier.
Timestamp format.
Timestamp timezone.
Numeric metric values.
Metric units.
Event type.
Source identification.
Payload size.
Metadata structure.

Invalid observations must not enter the detection pipeline.

Malformed observations should produce structured validation errors.

7. Output Data Contract — Proposed Version 1

AIE will produce versioned intelligence findings.

Example:

json
{
    "schema_version": "1.0",
    "finding_id": "finding-001",
    "node_id": "node-001",
    "timestamp": "2026-12-28T09:10:00Z",
    "category": "resource_anomaly",
    "severity": "high",
    "confidence": {
        "score": 0.91,
        "type": "estimated_detection_score",
        "calibrated": false
    },
    "summary": "Unusual resource consumption detected",
    "explanation": "CPU and memory behaviour deviated from the established baseline.",
    "evidence": [],
    "related_events": [],
    "recommended_actions": [],
    "detection_methods": [
        "statistical_detection",
        "behaviour_profiling"
    ],
    "processing_status": "new"
}

7.1 Output requirements

Every finding should support:

Stable finding ID.
Schema version.
Node ID.
Timestamp.
Category.
Severity.
Confidence.
Summary.
Explanation.
Supporting evidence.
Related observations.
Recommended investigation or response actions.
Detection methods.
Processing status.
7.2 Confidence interpretation

AIE confidence initially represents an estimated detection score.

It must not be presented as a calibrated probability.

Confidence calibration will require evaluation using labelled observations and suitable calibration methods.

7.3 Finding versus incident

A finding represents a detected observation or anomaly.

An incident represents a contextual grouping of related findings and observations.

These concepts must remain distinct in the internal data model.

8. Node Identity and Behavioural Baselines

The existing Django infrastructure application contains a Node model.

Its UUID will be the authoritative node identity.

AIE will accept that identifier through its integration boundary without importing Django models.

Conceptually:

text
Node UUID
    |
    +-- Behavioural profile
    |
    +-- Historical observations
    |
    +-- Detection results
    |
    +-- Intelligence findings
    |
    +-- Related incidents


Each node must maintain independent behavioural profiles.

Baseline records should support:

Node identifier.
Metric name.
Time window.
Statistical parameters.
Sample count.
Training period.
Last update.
Baseline version.
Profile state.

Potential profile states:

COLD_START
LEARNING
ACTIVE
STALE
DISABLED

Baseline updates must be controlled.

Confirmed anomalies should not automatically become normal baseline behaviour.

9. Storage Architecture

AIE will use repository abstractions.

The intelligence algorithms must not depend directly on a particular database implementation.

Initial storage responsibilities:

Historical observations.
Behavioural baselines.
Detection results.
Intelligence findings.
Incident relationships.
Processing metadata.

The initial implementation should avoid introducing a separate database.

PostgreSQL is the intended central persistence technology, subject to the existing platform's database configuration.

AIE should support in-memory repositories for unit testing.

Storage interfaces must be designed before selecting specific persistence implementations.

10. Security Architecture

All incoming telemetry and security observations are untrusted.

AIE must:

Validate external input.
Restrict payload sizes.
Enforce supported schema versions.
Reject malformed timestamps.
Avoid executing event content.
Avoid interpreting descriptions as instructions.
Restrict resource-intensive processing.
Preserve audit-relevant evidence.
Avoid logging secrets.
Protect node identity.
Validate output before publication.

AIE must not possess unrestricted infrastructure administration privileges.

No detection result should directly trigger privileged commands.

Layer 3 is exclusively responsible for authorized remediation.

11. Django Integration Architecture

Django is the central management platform.

AIE will remain independent of Django internally.

The integration boundary will provide:

Node identity mapping.
Validated observation delivery.
Finding persistence.
Incident persistence.
Authenticated API exposure.
Dashboard integration.

Initial integration flow:

text
Layer 1
    |
    v
AIE ingestion interface
    |
    v
AIE processing pipeline
    |
    v
Validated finding
    |
    v
Django integration adapter
    |
    v
Django persistence
    |
    v
Management dashboard


The exact Django application responsible for intelligence persistence and API endpoints will be selected after reviewing the complete existing application.

No existing Django models or endpoints should be overwritten.

12. Testing Strategy

AIE must be developed using automated testing.

12.1 Unit testing

Test:

Input validation.
Normalization.
Timestamp processing.
Baseline calculation.
Statistical detection.
Rule evaluation.
Classification.
Explanation generation.
12.2 Integration testing

Test:

Ingestion to preprocessing.
Preprocessing to profiling.
Profiling to detection.
Detection to correlation.
Correlation to classification.
Classification to finding generation.
12.3 Edge-case testing

Test:

Missing observations.
Malformed input.
Duplicate events.
Delayed telemetry.
Out-of-order timestamps.
Newly enrolled nodes.
Stale baselines.
Multiple nodes.
Unusual workload changes.
Insufficient historical data.
12.4 Detection evaluation

Evaluate:

Precision.
Recall.
False-positive rate.
False-negative rate.
Detection latency.
Correlation accuracy.
Processing throughput.
CPU overhead.
Memory overhead.

Use reproducible synthetic datasets initially.

Do not claim detection effectiveness without measured results.

13. Technology Selection

Initial technology candidates:

Technology	Purpose
Python 3.13	Core implementation
Pydantic	Schema validation
NumPy	Numerical calculations
pandas	Historical time-series processing
SciPy	Statistical analysis where needed
scikit-learn	Unsupervised ML
pytest	Automated testing
Django REST Framework	Management platform integration
PostgreSQL	Central persistence

Dependencies must be introduced incrementally.

Do not install unnecessary packages before their implementation phase.

Python 3.13 compatibility must be verified for selected dependency versions.

14. Development Roadmap
Phase 1 — Architecture and Repository Inspection

Deliverables:

Repository inspection.
Architecture specification.
Input/output contract proposals.
Module boundaries.
Integration strategy.
Test strategy.
Phase 2 — AIE Core

Deliverables:

Python package.
Configuration.
Pydantic schemas.
Input validation.
Telemetry ingestion.
Normalization.
Synthetic observations.
Initial tests.
Phase 3 — Behaviour Profiling

Deliverables:

Repository interfaces.
Node-specific baselines.
Rolling statistical profiles.
Historical profiling.
Cold-start handling.
Baseline versioning.
Phase 4 — Hybrid Detection

Deliverables:

Statistical detector.
Rule-based detector.
Isolation Forest evaluation.
Detection scoring.
Detection explanations.
Phase 5 — Contextual Correlation

Deliverables:

Event grouping.
Time-window correlation.
Related-event identification.
Duplicate suppression.
Incident updates.
Phase 6 — Incident Classification

Deliverables:

Severity classification.
Confidence scoring.
Operational impact assessment.
Incident lifecycle.
Phase 7 — Explainability

Deliverables:

Structured explanations.
Evidence references.
Baseline deviation descriptions.
Investigation recommendations.
Phase 8 — Django Integration

Deliverables:

Integration adapter.
Finding persistence.
Authenticated APIs.
Dashboard integration.
Phase 9 — Evaluation

Deliverables:

Synthetic evaluation datasets.
Detection performance results.
False-positive analysis.
Integration tests.
Performance evaluation.
Final documentation.
15. Git Development Workflow

Current development branch:

feature/aie-core

Development rules:

Do not push directly to main.
Preserve existing Django implementations.
Avoid modifying shared models without coordination.
Keep AIE independent of Django internals.
Commit completed, tested changes regularly.
Review Layer 1 input contracts with the other developer.
Submit completed work through pull requests into develop.
Preserve migration history.
Do not commit credentials or secrets.
16. Current Architecture Status

The following elements are established:

AIE is an independent Layer 2 subsystem.
Django remains the central management platform.
Existing Django Node UUID is the authoritative node identity.
Flask is excluded from the intended platform architecture.
Layer 1 input contracts remain provisional.
AIE output contracts are proposed as version 1.
Hybrid detection is the intended detection architecture.
AIE cannot independently execute remediation.
Modular Python implementation is the initial deployment approach.

Items requiring further agreement:

Final Layer 1 telemetry schema.
Final Layer 1 security-event schema.
Layer 1 delivery mechanism.
Historical observation retention.
Django intelligence persistence ownership.
Final API integration mechanism.
17. Final Design Principle

AIE must not simply identify unusual numbers.

It must understand the operational context of individual Linux nodes, evaluate deviations against historical behaviour, correlate supporting observations and generate evidence-backed intelligence.

The objective is to build a reliable, adaptive and explainable infrastructure intelligence subsystem.

AegisEdge-SHA1 — Aegis Intelligence Engine

Architecture Specification Version 1.0.0
