# app/schemas/notification.py
from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class NotificationBase(BaseModel):
    message: str
    status: str

class NotificationCreate(NotificationBase):
    user_id: int

class NotificationUpdate(NotificationBase):
    message: Optional[str] = None
    status: Optional[str] = None

class NotificationResponse(BaseModel):
    notification_id: int
    user_id: int
    message: str
    status: str
    created_at: datetime

    class Config:
        orm_mode = True
