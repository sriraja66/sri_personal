# app/schemas/blog.py
from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel

class BlogBase(BaseModel):
    title: str
    content: str

class BlogCreate(BlogBase):
    user_id: int

class BlogUpdate(BlogBase):
    title: Optional[str] = None
    content: Optional[str] = None

class BlogResponse(BlogBase):
    blog_id: int
    user_id: int
    created_at: datetime

    class Config:
        orm_mode = True
