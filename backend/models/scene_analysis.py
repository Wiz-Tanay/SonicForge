from pydantic import BaseModel, Field
from typing import List, Dict


class SceneAnalysis(BaseModel):
    scene_count: int = 0

    scenes: List[Dict] = Field(default_factory=list)

    emotional_transitions: List[str] = Field(default_factory=list)

    timeline_markers: List[Dict] = Field(default_factory=list)

    sfx_opportunities: List[str] = Field(default_factory=list)

    music_transitions: List[str] = Field(default_factory=list)