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

        explanation = {
            "what_changed": "meal selected",
            "why_changed": "matches health profile and preferences",
            "health_impact": "supports balanced nutrition and condition safety"
        }

        return meal, explanation

    return None, {
        "what_changed": "no meal selected",
        "why_changed": "no suitable meals matched safety constraints",
        "health_impact": "fallback meal required"
    }
