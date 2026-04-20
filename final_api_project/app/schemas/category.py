# app/schemas/category.py
from typing import Optional
from pydantic import BaseModel

class CategoryBase(BaseModel):
    category_name: str

class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(CategoryBase):
    category_name: Optional[str] = None

class CategoryResponse(CategoryBase):
    category_id: int

    class Config:
        orm_mode = True
