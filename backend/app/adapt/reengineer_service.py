from typing import Dict, Any, Tuple


def reengineer_meal(
    *,
    meal_id: str,
    actions: Dict[str, Any],
    current_meal_plan: Dict[str, Any],
    user_profile: Dict[str, Any],
    pantry_state: Dict[str, Any],
) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """
    Applies rule-approved actions to the meal plan.
    Member B scope: structural change only (no nutrition math).
    """

    updated_plan = current_meal_plan.copy()
    change_summary = {}

    if actions.get("action") != "REPLACE_MEAL":
        # Safety fallback
        return current_meal_plan, {
            "what_changed": "Nothing",
            "reason": "No safe re-engineering action approved",
        }

    replacement_meal = actions.get("replacement_meal")
    if not replacement_meal:
        return current_meal_plan, {
            "what_changed": "Nothing",
            "reason": "No valid replacement found",
        }

    # Replace the meal in today's plan
    for idx, meal in enumerate(updated_plan.get("meals", [])):
        if meal["meal_id"] == meal_id:
            updated_plan["meals"][idx] = replacement_meal
            break

    change_summary = {
        "what_changed": "Meal replaced",
        "from_meal_id": meal_id,
        "to_meal_id": replacement_meal.get("meal_id"),
        "reason": "Previous meal was skipped",
    }

    return updated_plan, change_summary
