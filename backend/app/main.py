from fastapi import FastAPI

from backend.app.routers import auth, user, meals, meal_plan
from backend.app.routers import feedback
from backend.app.routers import health_summary

app = FastAPI(title="NutriCart API")

app.include_router(auth.router)
app.include_router(user.router)
app.include_router(meals.router)
app.include_router(meal_plan.router)
app.include_router(feedback.router)
app.include_router(health_summary.router)
