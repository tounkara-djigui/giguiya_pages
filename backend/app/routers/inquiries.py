from datetime import timedelta

from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel, EmailStr, Field

from app.core.config import settings
from app.core.database import get_db
from app.core.utils import new_id, utcnow
from app.routers.auth import _client_ip
from app.schemas.auth import MessageOut
from app.services import email_templates as tpl
from app.services.email_service import try_send_email

router = APIRouter(prefix="/inquiries", tags=["inquiries"])
MAX_PER_HOUR = 5


class InquiryIn(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    phone: str | None = Field(default=None, max_length=40)
    message: str = Field(min_length=10, max_length=3000)
    website: str = Field(default="", max_length=200)


@router.post("", response_model=MessageOut, status_code=201)
async def create_inquiry(data: InquiryIn, request: Request):
    ok = MessageOut(message="Grazie! Abbiamo ricevuto la tua richiesta e ti risponderemo al più presto.")
    if data.website:
        return ok
    ip = _client_ip(request)
    recent = await get_db().inquiries.count_documents({"ip": ip, "created_at": {"$gte": utcnow() - timedelta(hours=1)}})
    if recent >= MAX_PER_HOUR:
        raise HTTPException(status_code=429, detail="Hai inviato troppe richieste. Riprova più tardi.")
    name, phone = data.name.strip(), (data.phone or "").strip() or None
    await get_db().inquiries.insert_one({
        "id": new_id(), "name": name, "email": data.email.lower(), "phone": phone,
        "message": data.message.strip(), "ip": ip, "created_at": utcnow(),
    })
    subject, html = tpl.inquiry_received(name, data.email, phone, data.message.strip())
    await try_send_email(to=settings.ADMIN_EMAIL, subject=subject, html=html, reply_to=data.email)
    return ok
