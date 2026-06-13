from backend.agents.orchestrator import Orchestrator

orchestrator = Orchestrator()

project = orchestrator.process_prompt(
    """
    Create a dark cyberpunk trailer.
    Heavy synth music.
    Rain ambience.
    Deep narrator voice.
    Duration 90 seconds.
    """
)

print(project.model_dump())