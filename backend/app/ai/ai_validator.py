from typing import Optional, Dict, Set


ALLOWED_AI_KEYS: Set[str] = {"substitutions", "notes"}


def validate_ai_suggestions(
    *,
    ai_output: Optional[Dict],
    allowed_ingredients: Set[str],
) -> Optional[Dict]:
    """
    Validates AI suggestions against strict rules.

    Returns:
    - validated subset of ai_output
    - or None if invalid / unsafe
    """

    if not ai_output or not isinstance(ai_output, dict):
        return None

    # Reject unknown keys
    for key in ai_output.keys():
        if key not in ALLOWED_AI_KEYS:
            return None

    validated: Dict = {}

    # Validate substitutions
    substitutions = ai_output.get("substitutions")
    if substitutions:
        if not isinstance(substitutions, dict):
            return None

        safe_subs = {}
        for ingredient, substitute in substitutions.items():
            if ingredient in allowed_ingredients and substitute in allowed_ingredients:
                safe_subs[ingredient] = substitute

        if safe_subs:
            validated["substitutions"] = safe_subs

    # Notes are optional and informational
    notes = ai_output.get("notes")
    if isinstance(notes, str):
        validated["notes"] = notes

    return validated if validated else None
