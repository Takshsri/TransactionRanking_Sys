from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.service.rank_service import get_rankings

router = APIRouter(
    prefix="/ranking",
    tags=["Ranking"]
)

@router.get("/")
def ranking(limit:int=10,db: Session = Depends(get_db)):
    return get_rankings(db,limit)