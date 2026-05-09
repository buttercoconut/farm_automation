# services.py
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, insert
from .models import Crop

# In a real project, use ORM models; here we use Pydantic for simplicity
async def get_crop_by_id(db: AsyncSession, crop_id: int):
    result = await db.execute(select(Crop).where(Crop.id == crop_id))
    return result.scalar_one_or_none()

async def create_crop(db: AsyncSession, crop: Crop):
    db_crop = Crop(**crop.dict())
    db.add(db_crop)
    await db.commit()
    await db.refresh(db_crop)
    return db_crop
