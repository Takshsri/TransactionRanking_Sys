from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models.user import User
from app.models.transaction import Transaction


def score_calculation(total_amount:float,transaction_count:int)->float:
    score = (total_amount * 0.7 ) + (transaction_count * 30)
    return round(score,2)

def process_tranaction(transaction_id:str,user_id:str,amount:float,db:Session):
    try:
        transaction = Transaction(transaction_id=transaction_id,user_id=user_id,amount=amount)
        db.add(transaction)
        user = (db.query(User).filter(User.user_id==user_id).with_for_update().first())


        if not user:
            user = User(user_id=user_id,total_amount=0,trans_count=0,score=0)
            db.add(user)
            db.flush()
        

        user.total_amount += amount
        user.trans_count += 1
        user.score = score_calculation(user.total_amount,user.trans_count)

        db.commit()
        db.refresh(user)
        return {
                "message": "Transaction recorded successfully",
                "user_id": user.user_id,
                "total_amount": user.total_amount,
                "transaction_count": user.trans_count,
                "score": user.score
            }
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409,detail="Transaction already processed")
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500,detail=str(e))
