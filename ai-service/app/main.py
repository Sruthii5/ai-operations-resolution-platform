# @rest controller and application setup
from fastapi import FastAPI
from app.schemas import (IncidentClassification,IncidentRequest)
from app.llm_service import LLMService

app = FastAPI(title="AI Operations Resolutions Platform",version = "0.1.0")

llm_service =LLMService()

@app.get("/health")
async def health():
    return {"status":"healthy"}

@app.post("/api/incidents/classify")
async def classify(incident:IncidentRequest):
    return await llm_service.classify(incident)