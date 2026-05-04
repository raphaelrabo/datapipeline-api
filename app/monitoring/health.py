import psutil
from datetime import datetime
from app.pipeline.ingestion import _pipeline_store


def get_health() -> dict:
    total = len(_pipeline_store)
    anomalies = sum(1 for r in _pipeline_store if r.anomaly)
    transformed = sum(1 for r in _pipeline_store if r.status == "transformed")

    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "system": {
            "cpu_percent": psutil.cpu_percent(interval=0.1),
            "memory_percent": psutil.virtual_memory().percent,
            "disk_percent": psutil.disk_usage("/").percent,
        },
        "pipeline": {
            "total_records": total,
            "transformed": transformed,
            "anomalies_detected": anomalies,
            "anomaly_rate": round(anomalies / total * 100, 2) if total > 0 else 0.0,
        },
    }
