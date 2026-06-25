from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.service.summary_service import get_user_summary

router = APIRouter(
    prefix="/summary",
    tags=["Summary"]
)


@router.get("/{user_id}")
def summary(
    user_id: str,
    db: Session = Depends(get_db)
):
    return get_user_summary(user_id, db)