from sqlalchemy import Column, Integer, String, ForeignKey
from app.core.database import Base

class Provider(Base):
    __tablename__ = "providers"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    skill = Column(String)
    experience = Column(String)
    hourly_rate = Column(String)
    description = Column(String)