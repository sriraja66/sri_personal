# app/schemas/tag.py
from typing import Optional
from pydantic import BaseModel

class TagBase(BaseModel):
    tag_name: str

class TagCreate(TagBase):
    pass

class TagUpdate(TagBase):
    tag_name: Optional[str] = None

class TagResponse(TagBase):
    tag_id: int

    class Config:
        orm_mode = True
