from sqlalchemy import func
from app.models.user import User


def get_rankings(db,limit:int):

    rankings = (
    db.query(
        func.dense_rank()
        .over(order_by=User.score.desc())
        .label("rank"),
        User.user_id,
        User.total_amount,
        User.trans_count,
        User.score,
    )
    .limit(limit)
    .all()
)

    return [
        {
            "rank": row.rank,
            "user_id": row.user_id,
            "total_amount": row.total_amount,
            "trans_count": row.trans_count,
            "score": row.score,
        }
        for row in rankings
    ]