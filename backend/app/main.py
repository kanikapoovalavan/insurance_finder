from fastapi import FastAPI

from app.api.routes import router
from app.models.base import Base
from app.db.session import engine

app = FastAPI(title="Smart Insurance Discovery and Benefit Evaluation System")
app.include_router(router)


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)
