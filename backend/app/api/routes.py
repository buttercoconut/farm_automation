# routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from ..database.database import async_session
from .models import Crop
from ..core.services import get_crop_by_id, create_crop

router = APIRouter(prefix="/crops", tags=["crops"])

@router.get("/{crop_id}", response_model=Crop)
async def read_crop(crop_id: int, db: AsyncSession = Depends(async_session)):
    crop = await get_crop_by_id(db, crop_id)
    if not crop:
        raise HTTPException(status_code=404, detail="Crop not found")
    return crop

@router.post("/", response_model=Crop)
async def add_crop(crop: Crop, db: AsyncSession = Depends(async_session)):
    return await create_crop(db, crop)
