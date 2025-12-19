from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.dialects.postgresql import ARRAY
from backend.app.core.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)

    age = Column(Integer)
    gender = Column(String)
    weight = Column(Float)
    health_conditions = Column(ARRAY(String))
    dietary_preferences = Column(ARRAY(String))
    allergies = Column(ARRAY(String))
    region = Column(String)
