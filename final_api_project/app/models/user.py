# app/models/user.py
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.database import Base


class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True)
    user_name = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    blogs = relationship("Blog", back_populates="owner")
    comments = relationship("Comment", back_populates="user")
    ratings = relationship("Rating", back_populates="user")
    notifications = relationship("Notification", back_populates="user")
    voice_notes = relationship("VoiceNote", back_populates="user")
