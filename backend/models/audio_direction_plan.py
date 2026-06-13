from pydantic import BaseModel, Field
from typing import Dict, List


class AudioDirectionPlan(BaseModel):
    music_strategy: Dict = Field(default_factory=dict)

    voice_strategy: Dict = Field(default_factory=dict)

    sfx_strategy: Dict = Field(default_factory=dict)

    mixing_strategy: Dict = Field(default_factory=dict)

    emotional_progression: List[str] = Field(default_factory=list)

    priority_order: List[str] = Field(default_factory=list)