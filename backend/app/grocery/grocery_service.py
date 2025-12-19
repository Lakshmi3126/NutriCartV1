from typing import Dict, Any, List


def update_groceries_for_meal_change(
    *,
    old_meal_plan: Dict[str, Any],
    new_meal_plan: Dict[str, Any],
    pantry_state: Dict[str, Any],
) -> bool:
    """
    Updates grocery list when a meal is re-engineered.
    Returns True if groceries were modified.
    """

    groceries_changed = False

    old_ingredients = _extract_ingredients(old_meal_plan)
    new_ingredients = _extract_ingredients(new_meal_plan)

    for ingredient, required_qty in new_ingredients.items():
        available_qty = pantry_state.get(ingredient, 0)

        old_required = old_ingredients.get(ingredient, 0)

        # Only act if requirement increased
        if required_qty > old_required:
            deficit = max(required_qty - available_qty, 0)

            if deficit > 0:
                _add_to_grocery_list(
                    name=ingredient,
                    quantity=deficit,
                    unit="grams",
                    source_reason="reengineering",
                )
                groceries_changed = True

    return groceries_changed


def _extract_ingredients(meal_plan: Dict[str, Any]) -> Dict[str, float]:
    """
    Extract ingredient → quantity mapping from meal plan.
    Assumes meal_plan already contains structured ingredients.
    """
    ingredients: Dict[str, float] = {}

    for meal in meal_plan.get("meals", []):
        for item in meal.get("ingredients", []):
            name = item["name"]
            qty = item["quantity"]
            ingredients[name] = ingredients.get(name, 0) + qty

    return ingredients


def _add_to_grocery_list(
    *,
    name: str,
    quantity: float,
    unit: str,
    source_reason: str,
) -> None:
    """
    Writes grocery item.
    Persistence layer handled elsewhere.
    """
    # This is intentionally deterministic & side-effect safe
    print(
        f"[GROCERY] Add {quantity}{unit} {name} | reason={source_reason}"
    )
