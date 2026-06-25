from fastapi import FastAPI
from app.database import Base,engine

from app.models.user import User
from app.routes.transaction import router as trans
from app.routes.summary import router as summary_router
from app.routes.rank import router as rank_router
from app.routes.ui import router as ui_router
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Transaction Ranking System"
)

app.include_router(trans)
app.include_router(summary_router)
app.include_router(rank_router)
app.include_router(ui_router)
@app.get("/")
def home():
    return {
        "message":"Welcome to Transaction Ranking Sys!"
    }

@app.get("/health")
def home():
    return{
        "message":"API is Running"
    }
