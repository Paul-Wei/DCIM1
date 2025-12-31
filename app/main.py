from fastapi import FastAPI
from app.api.devices import router as device_router
from app.models.base import Base
from app.db import engine

app = FastAPI()

# 创建数据库表
Base.metadata.create_all(bind=engine)

app.include_router(device_router)

