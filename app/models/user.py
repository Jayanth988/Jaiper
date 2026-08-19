from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.core.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String, nullable=False)

    email = Column(String, unique=True, nullable=False)

    phone = Column(String, unique=True)

    password_hash = Column(String, nullable=False)

    role = Column(String, default="CUSTOMER")

    created_at = Column(DateTime, default=datetime.utcnow)