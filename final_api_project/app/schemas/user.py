# app/schemas/user.py
from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class UserBase(BaseModel):
    user_name: str
    email: str


class UserCreate(UserBase):
    password: str


class UserUpdate(UserBase):
    user_name: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None


class UserResponse(UserBase):
    user_id: int
    created_at: datetime

    class Config:
        orm_mode = True
