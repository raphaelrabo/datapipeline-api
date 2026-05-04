from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.auth.routes import router as auth_router
from app.pipeline.routes import router as pipeline_router
from app.monitoring.routes import router as monitoring_router

app = FastAPI(
    title="DataPipeline API",
    description="Real-time data ingestion and monitoring platform",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/auth", tags=["Authentication"])
app.include_router(pipeline_router, prefix="/pipeline", tags=["Pipeline"])
app.include_router(monitoring_router, prefix="/monitoring", tags=["Monitoring"])


@app.get("/", tags=["Root"])
async def root():
    return {"message": "DataPipeline API v1.0.0", "status": "running"}
