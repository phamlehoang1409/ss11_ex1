from datetime import datetime

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from schemas import ParkingSlotCreate
from models import ParkingSlot
import crud

app = FastAPI()

Base.metadata.create_all(bind=engine)


def response(status, message, error, data, path):
    return {
        "statusCode": status,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.utcnow().isoformat()
    }


@app.post("/parking-slots", status_code=201)
def create_parking_slot(slot: ParkingSlotCreate, db: Session = Depends(get_db)):
    parking = crud.create_slot(db, slot)

    return response(
        201,
        "Thêm vị trí đỗ xe thành công",
        None,
        {
            "id": parking.id,
            "slot_code": parking.slot_code,
            "zone_name": parking.zone_name,
            "max_weight": parking.max_weight,
            "is_available": parking.is_available
        },
        "/parking-slots"
    )


@app.get("/parking-slots")
def get_all_slots(db: Session = Depends(get_db)):
    data = crud.get_slots(db)

    return response(
        200,
        "Lấy danh sách thành công",
        None,
        data,
        "/parking-slots"
    )


@app.get("/parking-slots/{slot_id}")
def get_slot(slot_id: int, db: Session = Depends(get_db)):
    parking = crud.get_slot(db, slot_id)

    return response(
        200,
        "Lấy chi tiết thành công",
        None,
        parking,
        f"/parking-slots/{slot_id}"
    )