from sqlalchemy import Column, Integer, String
from .base import Base
from pydantic import BaseModel

class DeviceCreate(BaseModel):
    name: str
    ip: str
    protocol: str
    endpoint: str

class DeviceRead(DeviceCreate):
    id: int


class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    ip = Column(String)
    protocol = Column(String)  # SNMP, REST, gNMI
    endpoint = Column(String)  # URL or SNMP community

