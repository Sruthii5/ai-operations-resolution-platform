# DTOS and validation annotations
#Pydantic enforces Literal values at runtime and automatically converts them into an enum in JSON Schema. 
# pydantic is standard approach for data schema validation if buildingwith fast api
#   
#   IncidentRequest is the input DTO. IncidentClassification is the output DTO.

from typing import Literal
from pydantic import BaseModel, Field, ConfigDict

class IncidentRequest(BaseModel):
    incident_id : str = Field(min_length=1,max_length=100)
    description : str = Field(min_length=1,max_length=4000)

class IncidentClassification(BaseModel):
    model_config = ConfigDict(extra="forbid")
    category: Literal[
        "CONFIGURATION",
        "DATABASE",
        "STREAMING",
        "UNKNOWN",
    ]

    severity: Literal[
        "LOW",
        "MEDIUM",
        "HIGH",
    ]

    requires_investigation: bool
    reason: str