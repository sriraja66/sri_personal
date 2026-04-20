# app/routers/blogs.py
from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.database.database import get_db
from app.models import Blog as BlogModel
from app.schemas import BlogCreate, BlogResponse, BlogUpdate

router = APIRouter(prefix="/blogs", tags=["blogs"])


@router.post("/", response_model=BlogResponse, status_code=201)
async def create_blog(blog: BlogCreate, db: AsyncSession = Depends(get_db)):
    db_blog = BlogModel(**blog.dict())
    db.add(db_blog)
    await db.commit()
    await db.refresh(db_blog)
    return db_blog


@router.get("/{blog_id}", response_model=BlogResponse)
async def get_blog(blog_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(BlogModel).where(BlogModel.blog_id == blog_id))
    blog = result.scalars().first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    return blog


@router.get("/", response_model=List[BlogResponse])
async def get_all_blogs(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(BlogModel))
    blogs = result.scalars().all()
    return list(blogs)


@router.put("/{blog_id}", response_model=BlogResponse)
async def update_blog(blog_id: int, blog: BlogUpdate, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(BlogModel).where(BlogModel.blog_id == blog_id))
    db_blog = result.scalars().first()
    if not db_blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    for key, value in blog.dict(exclude_unset=True).items():
        setattr(db_blog, key, value)
    await db.commit()
    await db.refresh(db_blog)
    return db_blog


@router.delete("/{blog_id}", status_code=204)
async def delete_blog(blog_id: int, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(BlogModel).where(BlogModel.blog_id == blog_id))
    blog = result.scalars().first()
    if not blog:
        raise HTTPException(status_code=404, detail="Blog not found")
    await db.delete(blog)
    await db.commit()
    return
