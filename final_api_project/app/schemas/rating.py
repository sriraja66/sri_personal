# app/schemas/rating.py
from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class RatingBase(BaseModel):
    rating_value: int

class RatingCreate(RatingBase):
    blog_id: int
    user_id: int

class RatingUpdate(RatingBase):
    rating_value: Optional[int] = None

class RatingResponse(RatingBase):
    rating_id: int
    blog_id: int
    user_id: int
    created_at: datetime

    class Config:
        orm_mode = True
