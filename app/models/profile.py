from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from app.core.database import Base


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        unique=True
    )

    profile_image = Column(String, nullable=True)

    city = Column(String, nullable=True)

    state = Column(String, nullable=True)

    bio = Column(String, nullable=True)

    user = relationship(
        "User",
        backref="profile"
    )