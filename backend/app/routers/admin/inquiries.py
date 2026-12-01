from datetime import datetime

from fastapi import APIRouter
from pydantic import BaseModel

from app.core.database import NO_ID, get_db

router = APIRouter(prefix="/inquiries")


class InquiryOut(BaseModel):
    id: str
    name: str
    email: str
    phone: str | None = None
    message: str
    created_at: datetime


@router.get("", response_model=list[InquiryOut])
async def list_inquiries():
    return await get_db().inquiries.find({}, NO_ID).sort("created_at", -1).to_list(1000)
