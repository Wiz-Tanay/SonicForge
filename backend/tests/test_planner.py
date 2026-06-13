from backend.agents.creative_brief_agent import CreativeBriefAgent
from backend.agents.gap_detection_agent import GapDetectionAgent
from backend.agents.planner_agent import PlannerAgent

brief_agent = CreativeBriefAgent()
gap_agent = GapDetectionAgent()
planner_agent = PlannerAgent()

brief = brief_agent.run(
    "Create a dark cyberpunk trailer with heavy synth music and rain sounds."
)

gap = gap_agent.run(brief)

plan = planner_agent.run(
    brief,
    gap
)

print(plan.model_dump())