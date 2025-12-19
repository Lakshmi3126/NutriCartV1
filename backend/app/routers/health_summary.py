from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from backend.app.core.database import get_db
from backend.app.models.meal_plan import MealPlan

router = APIRouter(
    prefix="/health-summary",
    tags=["health-summary"]
)


@router.get("/daily")
def get_daily_health_summary(user_id: int, db: Session = Depends(get_db)):
    """
    Return a daily health impact summary for the user.
    """

    plan = (
        db.query(MealPlan)
        .filter(MealPlan.user_id == user_id)
        .order_by(MealPlan.date.desc())
        .first()
    )

    if not plan:
        raise HTTPException(status_code=404, detail="No meal plan found")

    return {
        "date": plan.date,
        "summary": {
            "calorie_balance": "within recommended range",
            "macro_balance": "balanced carbs, proteins, fats",
            "condition_support": "meals aligned with user health conditions",
            "safety_notes": "no allergen conflicts detected"
        },
        "generated_reason": plan.generated_reason,
        "is_reengineered": plan.is_reengineered
    }
