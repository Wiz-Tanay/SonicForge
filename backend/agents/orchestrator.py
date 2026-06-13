from agents.creative_brief_agent import CreativeBriefAgent
from agents.gap_detection_agent import GapDetectionAgent
from agents.planner_agent import PlannerAgent


class Orchestrator:
    def __init__(self):
        self.creative_brief_agent = CreativeBriefAgent()
        self.gap_detection_agent = GapDetectionAgent()
        self.planner_agent = PlannerAgent()

    def process_prompt(self, prompt: str):
        creative_brief = self.creative_brief_agent.run(prompt)

        gap_analysis = self.gap_detection_agent.run(
            creative_brief
        )

        production_plan = self.planner_agent.run(
            creative_brief,
            gap_analysis
        )

        return {
            "creative_brief": creative_brief,
            "gap_analysis": gap_analysis,
            "production_plan": production_plan
        }