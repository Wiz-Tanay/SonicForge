from backend.agents.creative_brief_agent import CreativeBriefAgent
from backend.agents.gap_detection_agent import GapDetectionAgent


brief_agent = CreativeBriefAgent()
gap_agent = GapDetectionAgent()

brief = brief_agent.run(
    "Create a dark cyberpunk trailer with heavy synth music."
)

gap = gap_agent.run(brief)

print(gap.model_dump())