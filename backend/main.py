from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from db.database import engine, get_db, Base
import models.models

Base.metadata.create_all(bind=engine)  # creates tables on startup

app = FastAPI()

@app.get("/items")
def list_items(db: Session = Depends(get_db)):
    return db.query(models.Item).all()

@app.post("/items")
def create_item(name: str, db: Session = Depends(get_db)):
    item = models.Item(name=name)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item