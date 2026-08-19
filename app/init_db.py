from app.core.database import Base, engine
from app.models.user import User
from app.models.profile import Profile
from app.models.provider import Provider

from app.models.user import User
from app.models.profile import Profile

Base.metadata.create_all(bind=engine)

print("Database tables created successfully")