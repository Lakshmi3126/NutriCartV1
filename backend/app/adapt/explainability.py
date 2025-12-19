from typing import List, Dict, Any


def build_explanation(
    *,
    triggers: List[str],
    actions: List[str],
    change_summary: Dict[str, Any],
    user_profile: Dict[str, Any],
) -> Dict[str, str]:
    """
    Builds mandatory explainability for ANY re-engineered change.
    This output is shown directly to the user.
    """

    # WHAT CHANGED
    if "MEAL_REPLACED" in actions:
        what_changed = (
            f"{change_summary.get('old_meal_name')} was replaced with "
            f"{change_summary.get('new_meal_name')}."
        )
    elif "PORTION_ADJUSTED" in actions:
        what_changed = "Meal portion was adjusted."
    elif "INGREDIENT_SUBSTITUTED" in actions:
        what_changed = "One or more ingredients were substituted."
    else:
        what_changed = "Meal plan was updated."

    # WHY CHANGED
    if "MEAL_SKIPPED" in triggers:
        why_changed = "A previous meal was skipped."
    elif "PANTRY_SHORTAGE" in triggers:
        why_changed = "Required ingredients were unavailable in the pantry."
    elif "HEALTH_DATA_UPDATED" in triggers:
        why_changed = "Health information was updated."
    elif "SEASON_CHANGED" in triggers:
        why_changed = "Seasonal suitability was updated."
    else:
        why_changed = "User behavior triggered a safe adjustment."

    # HEALTH IMPACT (RULE-BASED, SAFE)
    health_conditions = user_profile.get("health_conditions", [])

    if "anemia" in health_conditions:
        health_impact = "Iron intake was preserved or improved."
    elif "diabetes" in health_conditions:
        health_impact = "Blood sugar–safe meal balance was maintained."
    else:
        health_impact = "Overall nutritional balance was maintained."

    return {
        "what_changed": what_changed,
        "why_changed": why_changed,
        "health_impact": health_impact,
    }
