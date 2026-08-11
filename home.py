from pydantic import BaseModel
from fastapi import Depends, FastAPI
from database import get_db,Love
from fastapi.middleware.cors import CORSMiddleware

import random

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Table(BaseModel):
    username: str
    crush_name: str

@app.post("/calculatelove")
def calculate(data: Table, db=Depends(get_db)):

    rec = db.query(Love).filter(
        Love.username == data.username,
        Love.crush_name == data.crush_name
    ).first()

    if rec:
        return {
            "message": f"Data already exists.",
            "username": rec.username,
            "crush_name": rec.crush_name,
            "love_percentage": rec.percentage
        }

    love_percentage = random.randint(10, 100)

    record = Love(
        username=data.username,
        crush_name=data.crush_name,
        percentage=love_percentage
    )

    db.add(record)
    db.commit()

    return {
        "message": f"{data.username} loves {data.crush_name}",
        "love_percentage": love_percentage
    }


@app.get("/delete")
def delete(db=Depends(get_db)):
    db.query(Love).delete()
    db.commit()
    return {"message": "Deleted successfully"}