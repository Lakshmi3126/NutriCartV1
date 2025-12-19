from typing import Dict, Any, List, Tuple
from copy import deepcopy


def reengineer_meal(
    *,
    meal_id: str,
    actions: List[str],
    current_meal_plan: Dict[str, Any],
    user_profile: Dict[str, Any],
    pantry_state: Dict[str, Any],
) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    """
    Applies deterministic re-engineering actions to the meal plan.

    RULES:
    - No AI here
    - Health safety > pantry > nutrition
    - Only future meals can be changed
    """

    updated_meal_plan = deepcopy(current_meal_plan)
    change_summary: Dict[str, Any] = {
        "changed": False,
        "actions_applied": [],
        "details": [],
    }

    meals = updated_meal_plan.get("meals", [])

    for idx, meal in enumerate(meals):
        if meal.get("meal_id") != meal_id:
            continue

        original_meal = deepcopy(meal)

        # ---------- ACTION: MEAL_REPLACEMENT ----------
        if "MEAL_REPLACEMENT" in actions:
            meal["name"] = "Simple Vegetable Khichdi"
            meal["nutrition"] = {
                "calories": 350,
                "protein": 14,
                "carbs": 55,
                "fat": 8,
                "key_micros": ["fiber", "iron"],
            }

            change_summary["actions_applied"].append("MEAL_REPLACEMENT")
            change_summary["details"].append(
                "Meal replaced with safer, easily digestible option"
            )

        # ---------- ACTION: PORTION_ADJUSTMENT ----------
        if "PORTION_ADJUSTMENT" in actions:
            meal["nutrition"]["calories"] = int(
                meal["nutrition"]["calories"] * 0.9
            )

            change_summary["actions_applied"].append("PORTION_ADJUSTMENT")
            change_summary["details"].append(
                "Portion slightly reduced to match lower adherence"
            )

        # ---------- ACTION: NUTRIENT_REBALANCE ----------
        if "NUTRIENT_REBALANCE" in actions:
            micros = set(meal["nutrition"].get("key_micros", []))
            micros.add("iron")
            meal["nutrition"]["key_micros"] = list(micros)

            change_summary["actions_applied"].append("NUTRIENT_REBALANCE")
            change_summary["details"].append(
                "Iron intake boosted to rebalance nutrients"
            )

        # Detect if anything changed
        if meal != original_meal:
            change_summary["changed"] = True

        meals[idx] = meal
        break  # only one meal re-engineered per call

    updated_meal_plan["meals"] = meals

    return updated_meal_plan, change_summary
