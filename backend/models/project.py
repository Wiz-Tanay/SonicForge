from pydantic import BaseModel, Field
from typing import List

from backend.models.creative_brief import CreativeBrief
from backend.models.production_plan import ProductionPlan
from backend.models.gap_analysis import GapAnalysis
from backend.models.scene_analysis import SceneAnalysis
from backend.models.audio_direction_plan import AudioDirectionPlan
from backend.models.critic_report import CriticReport
from backend.models.agent_log import AgentLog


class Project(BaseModel):
    project_id: str

    user_prompt: str

    project_type: str | None = None

    creative_brief: CreativeBrief | None = None

    gap_analysis: GapAnalysis | None = None

    production_plan: ProductionPlan | None = None

    scene_analysis: SceneAnalysis | None = None

    audio_direction_plan: AudioDirectionPlan | None = None

    critic_report: CriticReport | None = None

    assets: List[dict] = Field(default_factory=list)

    agent_logs: List[AgentLog] = Field(default_factory=list)

    status: str

    created_at: str

    updated_at: str