# Member B Integration Notes

## Entry Point
Use:
reengineer(...)

## Required Inputs
- current_feedback, previous_feedback
- required_ingredients {name: {quantity, unit}}
- pantry_items, pantry_quantities
- health_safe, nutrition_balanced, preference_conflict
- season_changed, allowed_ingredients

## Outputs
{
  actions: [string],
  grocery_items: [{name, quantity, unit, source_reason}],
  explainability: {what_changed, why, health_impact}
}

## Rules
- AI is advisory only
- NO_ACTION returned on conflicts
- Explainability always present
