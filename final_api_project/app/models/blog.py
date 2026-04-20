# app/models/blog.py
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Table
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.database import Base

blog_category_association = Table(
    "blog_category",
    Base.metadata,
    Column("blog_id", ForeignKey("blogs.blog_id"), primary_key=True),
    Column("category_id", ForeignKey("categories.category_id"), primary_key=True),
)

blog_tag_association = Table(
    "blog_tag",
    Base.metadata,
    Column("blog_id", ForeignKey("blogs.blog_id"), primary_key=True),
    Column("tag_id", ForeignKey("tags.tag_id"), primary_key=True),
)


class Blog(Base):
    __tablename__ = "blogs"

    blog_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"))
    title = Column(String)
    content = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    owner = relationship("User", back_populates="blogs")
    categories = relationship("Category", secondary=blog_category_association, back_populates="blogs")
    tags = relationship("Tag", secondary=blog_tag_association, back_populates="blogs")
    comments = relationship("Comment", back_populates="blog")
    ratings = relationship("Rating", back_populates="blog")
    voice_notes = relationship("VoiceNote", back_populates="blog")
