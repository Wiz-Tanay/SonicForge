from pydantic import BaseModel, Field
from typing import List


class CriticReport(BaseModel):
    passed: bool = False

    issues: List[str] = Field(default_factory=list)

    strengths: List[str] = Field(default_factory=list)

    recommendations: List[str] = Field(default_factory=list)

    confidence_score: float = 0.0