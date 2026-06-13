from pydantic import BaseModel, Field
from typing import List


class GapAnalysis(BaseModel):
    missing_fields: List[str] = Field(default_factory=list)

    low_confidence_fields: List[str] = Field(default_factory=list)

    contradictions: List[str] = Field(default_factory=list)

    assumptions: List[str] = Field(default_factory=list)

    clarification_questions: List[str] = Field(default_factory=list)

    overall_confidence: float = 0.0