from sqlalchemy import Column, Integer, String
from backend.app.core.database import Base


class Feedback(Base):
    __tablename__ = "feedback"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=False)
    meal_id = Column(Integer, nullable=False)
    status = Column(String, nullable=False)  # skipped / liked / disliked
