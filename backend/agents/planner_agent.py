from backend.models.creative_brief import CreativeBrief
from backend.models.gap_analysis import GapAnalysis
from backend.models.production_plan import ProductionPlan


class PlannerAgent:
    def run(
        self,
        creative_brief: CreativeBrief,
        gap_analysis: GapAnalysis
    ) -> ProductionPlan:

        outputs = creative_brief.required_outputs

        return ProductionPlan(
            music_required="music" in outputs,
            sfx_required="sound_effects" in outputs,
            voice_required="narration" in outputs,
            script_required=False,
            scene_analysis_required=False,
            music_plan={},
            sfx_plan={},
            voice_plan={},
            script_plan={},
            mixing_plan={},
            dependencies={},
            execution_order=[
                "creative_brief",
                "gap_analysis",
                "production_plan"
            ],
            estimated_generation_steps=3
        )