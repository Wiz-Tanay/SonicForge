from backend.models.creative_brief import CreativeBrief


class CreativeBriefAgent:
    def run(self, prompt: str) -> CreativeBrief:
        return CreativeBrief(
            project_type="mixed",
            title="Test Project",
            summary=prompt,
            theme="unknown",
            mood=["neutral"],
            audience="general",
            duration_seconds=60,
            style="cinematic",
            genre="general",
            complexity="medium",
            constraints=[],
            references=[],
            timeline_requirements=[],
            required_outputs=[
                "music",
                "sound_effects"
            ],
            voice_requirements={},
            music_requirements={},
            sfx_requirements={},
            confidence_score=0.5
        )