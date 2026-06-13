from pydantic import BaseModel, Field
from typing import List, Dict


class CreativeBrief(BaseModel):
    project_type: str

    title: str

    summary: str

    theme: str

    mood: List[str] = Field(default_factory=list)

    audience: str | None = None

    duration_seconds: int | None = None

    style: str | None = None

    genre: str | None = None

    complexity: str

    constraints: List[str] = Field(default_factory=list)

    references: List[str] = Field(default_factory=list)

    timeline_requirements: List[Dict] = Field(default_factory=list)

    required_outputs: List[str] = Field(default_factory=list)

    voice_requirements: Dict = Field(default_factory=dict)

    music_requirements: Dict = Field(default_factory=dict)

    sfx_requirements: Dict = Field(default_factory=dict)

    confidence_score: float