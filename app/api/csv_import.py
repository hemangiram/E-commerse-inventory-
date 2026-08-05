from fastapi import APIRouter, UploadFile, File, Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.services.csv_import_service import import_products_from_csv
from app.core.security import get_current_user, required_role
from app.models.user import User



router = APIRouter(prefix="/api/inventory", tags=["CSV"])


@router.post("/import-csv")
def upload_csv(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user:User = Depends(required_role("ADMIN"))
):
    return import_products_from_csv(file, db)

