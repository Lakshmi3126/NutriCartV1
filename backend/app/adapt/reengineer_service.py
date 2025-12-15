from typing import Dict, List, Optional

from .trigger_detector import detect_triggers, AdaptTrigger
from .rule_engine import evaluate_rules, AdaptAction
from .explainability import build_explainability

from backend.app.grocery.pantry_service import check_pantry_feasibility
from backend.app.grocery.grocery_service import generate_grocery_list

from backend.app.ai.ai_client import get_ai_suggestions
from backend.app.ai.ai_validator import validate_ai_suggestions


def reengineer(
    *,
    current_feedback: Optional[Dict],
    previous_feedback: Optional[Dict],
    required_ingredients: Dict,
    pantry_items: Dict,
    pantry_quantities: Dict,
    health_safe: bool,
    nutrition_balanced: bool,
    preference_conflict: bool,
    season_changed: bool,
    allowed_ingredients: set,
) -> Dict:
    """
    Orchestrates adaptation with strict rule enforcement.

    Returns:
    {
      "actions": [...],
      "grocery_items": [...],
      "explainability": {...}
    }
    """

    # 1️⃣ Detect triggers
    pantry_check = check_pantry_feasibility(
        required_ingredients={
            k: (v["quantity"], v["unit"]) for k, v in required_ingredients.items()
        },
        pantry_items=pantry_items,
    )

    triggers: List[AdaptTrigger] = detect_triggers(
        current_feedback=current_feedback,
        previous_feedback=previous_feedback,
        pantry_shortage=not pantry_check["is_pantry_feasible"],
        health_data_changed=not health_safe,
        season_changed=season_changed,
    )

    # 2️⃣ Rule evaluation
    decisions = evaluate_rules(
        triggers=triggers,
        health_safe=health_safe,
        pantry_feasible=pantry_check["is_pantry_feasible"],
        nutrition_balanced=nutrition_balanced,
        preference_conflict=preference_conflict,
    )

    # If NO_ACTION → return early with explanation
    if len(decisions) == 1 and decisions[0][0] == AdaptAction.NO_ACTION:
        return {
            "actions": [],
            "grocery_items": [],
            "explainability": build_explainability(decisions),
        }

    # 3️⃣ Optional AI (advisory)
    ai_raw = get_ai_suggestions(context={"triggers": [t.value for t in triggers]})
    ai_valid = validate_ai_suggestions(
        ai_output=ai_raw,
        allowed_ingredients=allowed_ingredients,
    )

    # (AI suggestions are NOT applied here; only passed forward if needed)

    # 4️⃣ Grocery generation (rule-based)
    grocery_items = generate_grocery_list(
        required_ingredients=required_ingredients,
        pantry_quantities=pantry_quantities,
        source_reason="re-engineer",
    )

    # 5️⃣ Explainability
    explainability = build_explainability(decisions, ai_valid)

    return {
        "actions": [action.value for action, _ in decisions],
        "grocery_items": grocery_items,
        "explainability": explainability,
    }
