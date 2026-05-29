from fastapi import FastAPI
from app.schemas import IncidentRequest, IncidentAnalysis
from app.agent.rules import analyze_incident

app = FastAPI(title="AI DevOps Incident Agent", version="1.0.0")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/analyze", response_model=IncidentAnalysis)
def analyze(request: IncidentRequest):
    return analyze_incident(request.model_dump())
