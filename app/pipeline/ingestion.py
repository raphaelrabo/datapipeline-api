import uuid
from datetime import datetime
from typing import Any, Dict, List
from pydantic import BaseModel


class DataRecord(BaseModel):
    source: str
    payload: Dict[str, Any]
    timestamp: datetime = None


class ProcessedRecord(BaseModel):
    id: str
    source: str
    payload: Dict[str, Any]
    processed_at: datetime
    status: str
    anomaly: bool = False


# In-memory storage (swap for PostgreSQL/ClickHouse in prod)
_pipeline_store: List[ProcessedRecord] = []


def ingest(record: DataRecord) -> ProcessedRecord:
    """Ingest a raw record into the pipeline."""
    record.timestamp = record.timestamp or datetime.utcnow()
    processed = ProcessedRecord(
        id=str(uuid.uuid4()),
        source=record.source,
        payload=record.payload,
        processed_at=datetime.utcnow(),
        status="ingested",
        anomaly=False,
    )
    _pipeline_store.append(processed)
    return processed


def get_all_records() -> List[ProcessedRecord]:
    return _pipeline_store


def get_records_by_source(source: str) -> List[ProcessedRecord]:
    return [r for r in _pipeline_store if r.source == source]


def get_record_by_id(record_id: str) -> ProcessedRecord | None:
    return next((r for r in _pipeline_store if r.id == record_id), None)
