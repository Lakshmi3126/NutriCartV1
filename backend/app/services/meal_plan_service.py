
from datetime import date
from backend.app.services.meal_service import select_meal

DEFAULT_PORTION = 1.0


def portion_multiplier(user):
    if user.weight and user.weight > 80:
        return 0.9
    if user.weight and user.weight < 50:
        return 1.1
    return DEFAULT_PORTION


def generate_daily_plan(user, meals_by_type):
    plan_meals = []
    portion = portion_multiplier(user)

    for meal_type, meals in meals_by_type.items():
        meal, explanation = select_meal(meals, user)

        if not meal:
            plan_meals.append({
                "meal_id": None,
                "name": "Balanced Vegetable Khichdi",
                "type": meal_type,
                "portion_multiplier": 1.0,
                "explainability": {
                    "what_changed": "fallback meal used",
                    "why_changed": "no safe meals available",
                    "health_impact": "neutral, balanced nutrition"
                }
            })
            continue

        plan_meals.append({
            "meal_id": meal.id,
            "name": meal.name,
            "type": meal_type,
            "portion_multiplier": portion,
            "explainability": explanation
        })

    return {
        "user_id": user.id,
        "date": date.today(),
        "meals": plan_meals,
        "generated_reason": "initial plan",
        "is_reengineered": False
    }


def reengineer_plan(existing_plan, feedback, user):
    updated_meals = []

    for meal in existing_plan["meals"]:
        if meal["meal_id"] == feedback.meal_id and feedback.status == "skipped":
            meal["explainability"] = {
                "what_changed": "meal skipped",
                "why_changed": "user skipped meal",
                "health_impact": "nutrients will be compensated in next meals"
            }
            existing_plan["is_reengineered"] = True
            existing_plan["generated_reason"] = "meal skipped"
        updated_meals.append(meal)

    existing_plan["meals"] = updated_meals
    return existing_plan


def select_meal(meals, user):
    """
    Select the safest suitable meal for a user with explainability.
    """

    for meal in meals:
        # Allergy safety
        if user.allergies:
            if any(allergy in meal.suitability_conditions for allergy in user.allergies):
                continue

        # Health condition safety
        if user.health_conditions:
            if not all(condition in meal.suitability_conditions for condition in user.health_conditions):
                continue

        # Meal accepted
        explanation = {
            "what_changed": "meal selected",
            "why_changed": "matches health profile and preferences",
            "health_impact": "supports balanced nutrition and condition safety"
        }

        return meal, explanation

    # No safe meal found
    return None, {
        "what_changed": "no meal selected",
        "why_changed": "no suitable meals matched safety constraints",
        "health_impact": "fallback meal required"
    }
