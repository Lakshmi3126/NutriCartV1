from typing import Dict, List
from .quantity_optimizer import optimize_quantities


ALLOWED_SOURCE_REASONS = {"meal", "substitution", "re-engineer"}


def generate_grocery_list(
    *,
    required_ingredients: Dict[str, Dict],
    pantry_quantities: Dict[str, float],
    source_reason: str,
) -> List[Dict]:
    """
    Generates grocery items based on required ingredients and pantry stock.

    required_ingredients:
      {
        "ingredient_name": {
            "quantity": float,
            "unit": str
        }
      }

    pantry_quantities:
      {
        "ingredient_name": float
      }

    source_reason:
      one of: meal | substitution | re-engineer
    """

    if source_reason not in ALLOWED_SOURCE_REASONS:
        raise ValueError(f"Invalid source_reason: {source_reason}")

    # Flatten quantities for optimizer
    required_qty_map = {
        name: data["quantity"] for name, data in required_ingredients.items()
    }

    optimized = optimize_quantities(
        required_ingredients=required_qty_map,
        pantry_quantities=pantry_quantities,
    )

    grocery_items: List[Dict] = []

    for ingredient, final_qty in optimized.items():
        grocery_items.append(
            {
                "name": ingredient,
                "quantity": final_qty,
                "unit": required_ingredients[ingredient]["unit"],
                "source_reason": source_reason,
            }
        )

    return grocery_items
