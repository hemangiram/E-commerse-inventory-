from fastapi import APIRouter, Depends

from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.services.analytics_service import inventory_summary


router = APIRouter(
    prefix="/api/analytics",
    tags=["Analytics"]
)


@router.get("/summary")
def get_inventory_summary(
    db: Session = Depends(get_db)
):

    return inventory_summary(db)

