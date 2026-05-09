# utils.py
import asyncio
from typing import Dict

# Placeholder for MQTT client; in real code use paho-mqtt or asyncio-mqtt
class MQTTClient:
    def __init__(self, broker_url: str):
        self.broker_url = broker_url
        self.subscriptions: Dict[str, callable] = {}

    async def connect(self):
        # Simulate connection delay
        await asyncio.sleep(0.1)

    def subscribe(self, topic: str, callback):
        self.subscriptions[topic] = callback

    async def simulate_incoming(self, topic: str, payload):
        if topic in self.subscriptions:
            await self.subscriptions[topic](payload)

# Placeholder for Modbus client; in real code use pymodbus
class ModbusClient:
    def __init__(self, host: str, port: int):
        self.host = host
        self.port = port

    async def write_coil(self, address: int, value: bool):
        # Simulate write delay
        await asyncio.sleep(0.05)
        print(f"Modbus write coil {address} -> {value}")

# Irrigation logic
from .config import settings

async def irrigation_controller(mqtt: MQTTClient, modbus: ModbusClient):
    async def on_soil_moisture(payload):
        # Assume payload is a dict with 'field_id' and 'moisture'
        moisture = payload.get("moisture")
        if moisture is None:
            return
        if moisture < settings.IRRIGATION_THRESHOLD:
            # Activate pump for this field (address mapping example)
            await modbus.write_coil(address=payload.get("field_id", 0), value=True)
            print(f"Irrigation started for field {payload.get('field_id')} due to low moisture {moisture}%")
        else:
            await modbus.write_coil(address=payload.get("field_id", 0), value=False)
            print(f"Irrigation stopped for field {payload.get('field_id')} moisture {moisture}%")

    await mqtt.connect()
    await modbus.write_coil(address=0, value=False)  # Ensure pumps off at start
    mqtt.subscribe("farm/soil_moisture", on_soil_moisture)

# In real application, run this in background task
