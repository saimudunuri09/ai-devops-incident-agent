from pydantic import BaseModel
from typing import List, Optional

class IncidentRequest(BaseModel):
    pod_name: str
    namespace: str = "default"
    status: str
    logs: Optional[str] = ""
    events: Optional[str] = ""
    describe_output: Optional[str] = ""

class IncidentAnalysis(BaseModel):
    probable_root_cause: str
    severity: str
    evidence: List[str]
    recommended_commands: List[str]
    fix_steps: List[str]
