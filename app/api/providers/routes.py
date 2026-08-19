from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.provider import Provider
from app.schemas.provider import (
    ProviderCreate,
    ProviderResponse
)

router = APIRouter(
    prefix="/providers",
    tags=["Providers"]
)

@router.post(
    "/",
    response_model=ProviderResponse
)
def create_provider(
    provider: ProviderCreate,
    db: Session = Depends(get_db)
):
    new_provider = Provider(
        **provider.dict()
    )

    db.add(new_provider)
    db.commit()
    db.refresh(new_provider)

    return new_provider


@router.get("/{provider_id}")
def get_provider(
    provider_id: int,
    db: Session = Depends(get_db)
):
    return (
        db.query(Provider)
        .filter(
            Provider.id == provider_id
        )
        .first()
    )