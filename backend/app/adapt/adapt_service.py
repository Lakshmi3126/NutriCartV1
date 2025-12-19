from typing import Dict, Any

from app.adapt.trigger_detector import detect_triggers
from app.adapt.rule_engine import decide_actions
from app.adapt.reengineer_service import reengineer_meal
from app.adapt.explainability import build_explanation

from app.grocery.grocery_service import update_groceries_for_meal_change


def handle_meal_feedback(
    *,
    user_id: str,
    meal_id: str,
    feedback_status: str,
    current_meal_plan: Dict[str, Any],
    pantry_state: Dict[str, Any],
    user_profile: Dict[str, Any],
) -> Dict[str, Any]:
    """
    ENTRY POINT for adaptive re-engineering.

    Called AFTER feedback is stored.
    Handles ONLY adaptation logic (Member B scope).
    """

    # 1️⃣ Detect triggers (MEAL_SKIPPED, etc.)
    triggers = detect_triggers(
        feedback_status=feedback_status,
        pantry_state=pantry_state,
        user_profile=user_profile,
    )

    if not triggers:
        # No adaptation required
        return {
            "reengineered": False,
            "meal_plan": current_meal_plan,
            "groceries_updated": False,
            "explanation": None,
        }

    # 2️⃣ Decide what actions are allowed (RULES > AI)
    actions = decide_actions(
        triggers=triggers,
        user_profile=user_profile,
        pantry_state=pantry_state,
        current_meal_plan=current_meal_plan,
    )

    if not actions:
        # Safety: do nothing if rules block changes
        return {
            "reengineered": False,
            "meal_plan": current_meal_plan,
            "groceries_updated": False,
            "explanation": {
                "what_changed": "Nothing",
                "why_changed": "Current meal was safer than alternatives",
                "health_impact": "No negative impact",
            },
        }

    # 3️⃣ Re-engineer the meal plan
    updated_meal_plan, change_summary = reengineer_meal(
        meal_id=meal_id,
        actions=actions,
        current_meal_plan=current_meal_plan,
        user_profile=user_profile,
        pantry_state=pantry_state,
    )

    # 4️⃣ Update groceries ONLY if meal ingredients changed
    groceries_updated = update_groceries_for_meal_change(
        old_meal_plan=current_meal_plan,
        new_meal_plan=updated_meal_plan,
        pantry_state=pantry_state,
    )

    # 5️⃣ Build mandatory explainability (NON-OPTIONAL)
    explanation = build_explanation(
        triggers=triggers,
        actions=actions,
        change_summary=change_summary,
        user_profile=user_profile,
    )

    return {
        "reengineered": True,
        "meal_plan": updated_meal_plan,
        "groceries_updated": groceries_updated,
        "explanation": explanation,
    }
