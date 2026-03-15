from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from database import SessionLocal, engine
from models import Participant
from schemas import ParticipantCreate
from database import Base

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/participants")
def create_participant(participant: ParticipantCreate, db: Session = Depends(get_db)):

    existing = db.query(Participant).filter(
        Participant.email == participant.email
    ).first()

    if existing:
        raise HTTPException(status_code=422, detail="Email already exists")

    new_participant = Participant(**participant.model_dump())

    db.add(new_participant)
    db.commit()
    db.refresh(new_participant)

    return new_participant


@app.get("/participants/event/{event_name}")
def get_participants(event_name: str, db: Session = Depends(get_db)):

    participants = db.query(Participant).filter(
        Participant.event == event_name
    ).all()

    return participants