from typing import List, Tuple, Optional, Dict
from .rule_engine import AdaptAction


def build_explainability(
    decisions: List[Tuple[AdaptAction, str]],
    ai_notes: Optional[Dict] = None,
) -> Dict:
    """
    Builds explainability payload for frontend consumption.
    """

    what_changed = []
    why_changed = []
    health_impact = []

    for action, reason in decisions:
        if action == AdaptAction.NO_ACTION:
            continue

        what_changed.append(action.value.replace("_", " ").title())
        why_changed.append(reason)

        if action in {
            AdaptAction.REPLACE_MEAL,
            AdaptAction.REBALANCE_NUTRIENTS,
            AdaptAction.ADJUST_PORTION,
        }:
            health_impact.append("Improves nutritional safety and balance.")

        if action == AdaptAction.SUBSTITUTE_INGREDIENT:
            health_impact.append("Maintains meal feasibility without compromising health.")

    explanation = {
        "what_changed": what_changed,
        "why": why_changed,
        "health_impact": health_impact,
    }

    if ai_notes and "notes" in ai_notes:
        explanation["additional_context"] = ai_notes["notes"]

    return explanation