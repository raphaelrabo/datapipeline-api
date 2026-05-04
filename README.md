# DataPipeline API

A production-ready **real-time data ingestion and monitoring platform** built with FastAPI, designed for industrial and enterprise environments.

![CI](https://github.com/yourusername/datapipeline-api/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111-green)
![Docker](https://img.shields.io/badge/docker-ready-blue)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

## Overview

DataPipeline API is a RESTful backend service that handles structured data ingestion from heterogeneous sources (IoT sensors, external APIs, internal services), applies transformation logic with anomaly detection, and exposes monitoring metrics — all secured with JWT authentication.

Designed with scalability and observability in mind, this project follows clean architecture principles with a clear separation between ingestion, transformation, and monitoring layers.

## Features

- **JWT Authentication** — Secure token-based auth with bcrypt password hashing
- **Data Ingestion** — Accept structured payloads from any source via REST
- **Transform Pipeline** — Normalization + configurable anomaly detection rules
- **Anomaly Flagging** — Automatic detection and isolation of out-of-threshold records
- **System Metrics** — Real-time CPU, memory, disk usage + pipeline KPIs
- **Dockerized** — Single-command deployment with Docker Compose
- **CI/CD** — GitHub Actions pipeline: test → build → verify

## Architecture

```
┌────────────────────────────────────────────────┐
│                  FastAPI App                   │
├──────────────┬─────────────────┬───────────────┤
│   /auth      │   /pipeline     │  /monitoring  │
│  JWT tokens  │  ingest         │  health check │
│  register    │  transform      │  metrics      │
│  login       │  anomaly detect │  system stats │
└──────────────┴─────────────────┴───────────────┘
```

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Framework | FastAPI 0.111 |
| Auth | JWT (python-jose) + bcrypt (passlib) |
| Validation | Pydantic v2 |
| Monitoring | psutil |
| Testing | pytest + httpx TestClient |
| Containerization | Docker + Docker Compose |
| CI/CD | GitHub Actions |

## Getting Started

### With Docker (recommended)

```bash
git clone https://github.com/yourusername/datapipeline-api.git
cd datapipeline-api
docker-compose up --build
```

API available at: `http://localhost:8000`  
Swagger UI: `http://localhost:8000/docs`

### Local setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## API Usage

### 1. Authenticate

```bash
curl -X POST http://localhost:8000/auth/token \
  -d "username=admin&password=admin1234"
```

Response:
```json
{"access_token": "eyJ...", "token_type": "bearer"}
```

### 2. Ingest a data record

```bash
curl -X POST http://localhost:8000/pipeline/ingest \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"source": "sensor-idf-01", "payload": {"temperature": 22.5, "pressure": 1013}}'
```

### 3. Transform & detect anomalies

```bash
curl -X POST http://localhost:8000/pipeline/transform/<record_id> \
  -H "Authorization: Bearer <token>"
```

### 4. View anomalies

```bash
curl http://localhost:8000/pipeline/anomalies \
  -H "Authorization: Bearer <token>"
```

### 5. System metrics

```bash
curl http://localhost:8000/monitoring/metrics \
  -H "Authorization: Bearer <token>"
```

## Running Tests

```bash
pytest tests/ -v
```

```
tests/test_auth.py::test_login_success          PASSED
tests/test_auth.py::test_login_wrong_password   PASSED
tests/test_auth.py::test_register_and_login     PASSED
tests/test_auth.py::test_me_endpoint            PASSED
tests/test_pipeline.py::test_ingest_record      PASSED
tests/test_pipeline.py::test_transform_record   PASSED
tests/test_pipeline.py::test_anomaly_detection  PASSED
tests/test_pipeline.py::test_list_records       PASSED
tests/test_pipeline.py::test_filter_by_source   PASSED
tests/test_pipeline.py::test_health_public      PASSED
tests/test_pipeline.py::test_metrics_authenticated PASSED
```

## Roadmap

- [ ] PostgreSQL persistence with SQLAlchemy
- [ ] Background task queue (Celery + Redis)
- [ ] Webhook notifications on anomaly detection
- [ ] Angular dashboard for real-time monitoring
- [ ] Kubernetes deployment manifests

## License

MIT — Raphaël, 2025
