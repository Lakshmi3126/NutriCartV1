from typing import Dict, Any, List


def update_groceries_for_meal_change(
    *,
    old_meal_plan: Dict[str, Any],
    new_meal_plan: Dict[str, Any],
    pantry_state: Dict[str, Any],
) -> bool:
    """
    Updates grocery requirements ONLY if meal ingredients changed.

    Returns:
        bool -> whether grocery list was updated
    """

    old_ingredients = _collect_ingredients(old_meal_plan)
    new_ingredients = _collect_ingredients(new_meal_plan)

    if old_ingredients == new_ingredients:
        # No grocery impact
        return False

    grocery_updates = {}

    for ingredient, qty in new_ingredients.items():
        pantry_qty = pantry_state.get(ingredient, 0)

        required = max(qty - pantry_qty, 0)

        if required > 0:
            grocery_updates[ingredient] = {
                "quantity": required,
                "unit": "grams",
                "source_reason": "reengineering",
            }

    # In v1 we assume grocery list persistence happens elsewhere
    # This function only computes correctness & intent
    return bool(grocery_updates)


def _collect_ingredients(meal_plan: Dict[str, Any]) -> Dict[str, float]:
    """
    Extracts ingredient quantities from a meal plan.
    Deterministic, rule-safe.
    """

    ingredients: Dict[str, float] = {}

    for meal in meal_plan.get("meals", []):
        for ing in meal.get("ingredients", []):
            name = ing["name"]
            qty = ing["quantity"]

            ingredients[name] = ingredients.get(name, 0) + qty

    return ingredients
