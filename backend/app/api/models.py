# models.py
from pydantic import BaseModel, Field
from typing import Optional

class Crop(BaseModel):
    id: Optional[int] = Field(None, description="Primary key")
    name: str = Field(..., description="Crop name, e.g., Wheat")
    variety: str = Field(..., description="Crop variety or strain")
    planting_date: str = Field(..., description="ISO date string of planting")
    expected_harvest_date: str = Field(..., description="ISO date string of expected harvest")
    irrigation_schedule_id: Optional[int] = Field(None, description="Foreign key to IrrigationSchedule")

    class Config:
        orm_mode = True
