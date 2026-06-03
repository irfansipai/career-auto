from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.models.lead import ApplicationRecord
from app.schemas.lead_schema import ApplicationResponse

router = APIRouter()

@router.get("/applications", response_model=List[ApplicationResponse])
def get_applications(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Fetch all applications from the Neon database."""
    apps = db.query(ApplicationRecord).order_by(ApplicationRecord.id.desc()).offset(skip).limit(limit).all()
    return apps