from backend.agents.creative_brief_agent import CreativeBriefAgent


agent = CreativeBriefAgent()

result = agent.run(
    "Create a dark cyberpunk trailer with heavy synth music and rain sounds."
)

print(result.model_dump())