from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import Base, engine
from . import models
from .routes.predict import router as predict_router
from .routes.applications import router as applications_router


def create_tables():
    Base.metadata.create_all(bind=engine)


app = FastAPI(title="Explainable Credit Risk API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

create_tables()

app.include_router(predict_router)
app.include_router(applications_router)


@app.get("/")
def root():
    return {"status": "ok", "message": "Credit Risk API is running"}
