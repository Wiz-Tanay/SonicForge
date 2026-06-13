from pydantic import BaseModel, Field
from typing import List

from models.creative_brief import CreativeBrief
from models.production_plan import ProductionPlan
from models.agent_log import AgentLog


class Project(BaseModel):
    project_id: str

    user_prompt: str

    project_type: str

    creative_brief: CreativeBrief | None = None

    production_plan: ProductionPlan | None = None

    assets: List[dict] = Field(default_factory=list)

    agent_logs: List[AgentLog] = Field(default_factory=list)

    status: str

    created_at: str

    updated_at: str