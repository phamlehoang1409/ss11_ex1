from fastapi import HTTPException
from sqlalchemy.orm import Session
from models import ParkingSlot


def create_slot(db: Session, slot):
    parking = ParkingSlot(**slot.model_dump())

    try:
        db.add(parking)
        db.commit()
        db.refresh(parking)
        return parking

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Slot code already exists"
        )


def get_slots(db: Session):
    return db.query(ParkingSlot).all()


def get_slot(db: Session, slot_id: int):
    parking = db.query(ParkingSlot).filter(ParkingSlot.id == slot_id).first()

    if parking is None:
        raise HTTPException(
            status_code=404,
            detail="Parking slot not found"
        )

    return parking