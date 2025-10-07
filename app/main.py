from fastapi import FastAPI
from .database import SessionLocal
from .models import Reel
from .create_db import create_all

app = FastAPI()

@app.on_event("startup")
def startup():
    create_all()

@app.get("/health")
def health():
    return {"ok": True}

# endpoint simple para listar reels
@app.get("/reels")
def list_reels():
    db = SessionLocal()
    rows = db.query(Reel).all()
    db.close()
    return rows
