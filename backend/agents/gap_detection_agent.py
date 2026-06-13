from backend.models.creative_brief import CreativeBrief
from backend.models.gap_analysis import GapAnalysis


class GapDetectionAgent:
    def run(
        self,
        creative_brief: CreativeBrief
    ) -> GapAnalysis:

        missing_fields = []

        if not creative_brief.theme:
            missing_fields.append("theme")

        if not creative_brief.mood:
            missing_fields.append("mood")

        if not creative_brief.required_outputs:
            missing_fields.append("required_outputs")

        return GapAnalysis(
            missing_fields=missing_fields,
            low_confidence_fields=[],
            contradictions=[],
            assumptions=[],
            clarification_questions=[],
            overall_confidence=creative_brief.confidence_score
        )