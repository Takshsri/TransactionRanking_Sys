from fastapi import HTTPException

from app.models.user import User


def get_user_summary(user_id: str, db):

    user = (
        db.query(User)
        .filter(User.user_id == user_id)
        .first()
    )

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    average_amount = 0

    if user.trans_count > 0:
        average_amount = round(
            user.total_amount / user.trans_count,
            2
        )

    return {
        "user_id": user.user_id,
        "total_amount": user.total_amount,
        "transaction_count": user.trans_count,
        "average_amount": average_amount,
        "score": user.score
    }