

# app/schemas/comment.py
from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class CommentBase(BaseModel):
    comment_text: str

class CommentCreate(CommentBase):
    blog_id: int
    user_id: int

class CommentUpdate(CommentBase):
    comment_text: Optional[str] = None

class CommentResponse(CommentBase):
    comment_id: int
    blog_id: int
    user_id: int
    created_at: datetime

    class Config:
        orm_mode = True
