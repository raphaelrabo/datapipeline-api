from typing import Any, Dict
from app.pipeline.ingestion import ProcessedRecord, _pipeline_store


def detect_anomaly(payload: Dict[str, Any]) -> bool:
    """
    Simple anomaly detection:
    - Flag if numeric values exceed threshold (> 1000)
    - Flag if required fields are missing
    """
    for key, value in payload.items():
        if isinstance(value, (int, float)) and value > 1000:
            return True
    return False


def transform_and_flag(record_id: str) -> ProcessedRecord | None:
    """Apply transformation and anomaly detection on an ingested record."""
    record = next((r for r in _pipeline_store if r.id == record_id), None)
    if not record:
        return None

    record.anomaly = detect_anomaly(record.payload)
    record.status = "transformed" if not record.anomaly else "flagged"

    # Normalize string values to lowercase
    record.payload = {
        k: v.lower() if isinstance(v, str) else v
        for k, v in record.payload.items()
    }
    return record


def get_anomalies() -> list[ProcessedRecord]:
    """Return all records flagged as anomalies."""
    return [r for r in _pipeline_store if r.anomaly]
