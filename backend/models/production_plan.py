from pydantic import BaseModel, Field
from typing import Dict, List


class ProductionPlan(BaseModel):
    music_required: bool = False

    sfx_required: bool = False

    voice_required: bool = False

    script_required: bool = False

    scene_analysis_required: bool = False

    music_plan: Dict = Field(default_factory=dict)

    sfx_plan: Dict = Field(default_factory=dict)

    voice_plan: Dict = Field(default_factory=dict)

    script_plan: Dict = Field(default_factory=dict)

    mixing_plan: Dict = Field(default_factory=dict)

    dependencies: Dict = Field(default_factory=dict)

    execution_order: List[str] = Field(default_factory=list)

    estimated_generation_steps: int = 0