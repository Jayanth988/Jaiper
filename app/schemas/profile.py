from pydantic import BaseModel


class ProfileCreate(BaseModel):
    profile_image: str | None = None
    city: str | None = None
    state: str | None = None
    bio: str | None = None


class ProfileResponse(ProfileCreate):
    id: int
    user_id: int

    class Config:
        from_attributes = True