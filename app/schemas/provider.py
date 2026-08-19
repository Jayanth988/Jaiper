from pydantic import BaseModel

class ProviderCreate(BaseModel):
    user_id: int
    skill: str
    experience: str
    hourly_rate: str
    description: str


class ProviderResponse(ProviderCreate):
    id: int

    class Config:
        from_attributes = True