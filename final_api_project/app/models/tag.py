# app/models/tag.py
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.database.database import Base


class Tag(Base):
    __tablename__ = "tags"

    tag_id = Column(Integer, primary_key=True, index=True)
    tag_name = Column(String, unique=True, index=True)

    blogs = relationship("Blog", secondary="blog_tag", back_populates="tags")
