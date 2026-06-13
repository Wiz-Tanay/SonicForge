from datetime import datetime
from uuid import uuid4

from backend.agents.creative_brief_agent import CreativeBriefAgent
from backend.agents.gap_detection_agent import GapDetectionAgent
from backend.agents.planner_agent import PlannerAgent

from backend.models.project import Project


class Orchestrator:
    def __init__(self):
        self.creative_brief_agent = CreativeBriefAgent()
        self.gap_detection_agent = GapDetectionAgent()
        self.planner_agent = PlannerAgent()

    def process_prompt(self, prompt: str) -> Project:
        now = datetime.utcnow().isoformat()

        project = Project(
            project_id=str(uuid4()),
            user_prompt=prompt,
            status="processing",
            created_at=now,
            updated_at=now
        )

        creative_brief = self.creative_brief_agent.run(prompt)

        gap_analysis = self.gap_detection_agent.run(
            creative_brief
        )

        production_plan = self.planner_agent.run(
            creative_brief,
            gap_analysis
        )

        project.project_type = creative_brief.project_type

        project.creative_brief = creative_brief

        project.gap_analysis = gap_analysis

        project.production_plan = production_plan

        project.status = "planned"

        project.updated_at = datetime.utcnow().isoformat()

        return project