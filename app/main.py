from fastapi import FastAPI

from app.core.config import settings

from app.api.auth.routes import router as auth_router
from app.api.profiles.routes import router as profile_router
from app.api.users.routes import router as user_router
from app.api.providers.routes import router as provider_router

app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0"
)

app.include_router(auth_router)
app.include_router(profile_router)
app.include_router(user_router)
app.include_router(provider_router)

@app.get("/")
def root():
    return {
        "message": settings.APP_NAME
    }