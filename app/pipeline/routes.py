from fastapi import APIRouter, HTTPException, Depends
from typing import List
from app.pipeline.ingestion import DataRecord, ProcessedRecord, ingest, get_all_records, get_records_by_source, get_record_by_id
from app.pipeline.transform import transform_and_flag, get_anomalies
from app.auth.routes import get_current_user

router = APIRouter()


@router.post("/ingest", response_model=ProcessedRecord, status_code=201)
async def ingest_data(record: DataRecord, current_user: dict = Depends(get_current_user)):
    """Ingest a new data record into the pipeline."""
    return ingest(record)


@router.post("/transform/{record_id}", response_model=ProcessedRecord)
async def transform_record(record_id: str, current_user: dict = Depends(get_current_user)):
    """Apply transformation and anomaly detection to a record."""
    result = transform_and_flag(record_id)
    if not result:
        raise HTTPException(status_code=404, detail="Record not found")
    return result


@router.get("/records", response_model=List[ProcessedRecord])
async def list_records(source: str = None, current_user: dict = Depends(get_current_user)):
    """List all records, optionally filtered by source."""
    if source:
        return get_records_by_source(source)
    return get_all_records()


@router.get("/records/{record_id}", response_model=ProcessedRecord)
async def get_record(record_id: str, current_user: dict = Depends(get_current_user)):
    """Get a specific record by ID."""
    record = get_record_by_id(record_id)
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    return record


@router.get("/anomalies", response_model=List[ProcessedRecord])
async def list_anomalies(current_user: dict = Depends(get_current_user)):
    """List all records flagged as anomalies."""
    return get_anomalies()
