from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import TransactionRequest
from app.service.tran_service import process_tranaction

router = APIRouter(prefix="/transaction",tags=["Transaction"])


@router.post("/")
def create_transaction(payload:TransactionRequest,db:Session=Depends(get_db)):
    return process_tranaction(transaction_id=payload.transaction_id,user_id=payload.user_id,amount=payload.amount,db=db)
