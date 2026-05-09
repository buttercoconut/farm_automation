# main.py
import asyncio
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .app.api.routes import router as crop_router
from .app.core.utils import MQTTClient, ModbusClient, irrigation_controller
from .config import settings

app = FastAPI(title="Farm Automation API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(crop_router)

# Background tasks for irrigation control
@app.on_event("startup")
async def startup_event():
    mqtt = MQTTClient(settings.MQTT_BROKER_URL)
    modbus = ModbusClient(settings.MODBUS_HOST, settings.MODBUS_PORT)
    asyncio.create_task(irrigation_controller(mqtt, modbus))

# Simple health check
@app.get("/health")
async def health():
    return {"status": "ok"}
