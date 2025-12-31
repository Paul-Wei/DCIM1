from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..db import SessionLocal
from ..models.device import Device
from ..models.device import DeviceCreate, DeviceRead

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/devices", response_model=list[DeviceRead])
def list_devices(db: Session = Depends(get_db)):
    return db.query(Device).all()

@router.post("/devices", response_model=DeviceRead)
def create_device(device: DeviceCreate, db: Session = Depends(get_db)):
    obj = Device(**device.dict())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

@router.get("/devices/{device_id}", response_model=DeviceRead)
def get_device(device_id: int, db: Session = Depends(get_db)):
    return db.query(Device).filter(Device.id == device_id).first()

