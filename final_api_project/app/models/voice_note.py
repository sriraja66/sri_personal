# app/models/voice_note.py
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.database import Base


class VoiceNote(Base):
    __tablename__ = "voice_notes"

    voice_note_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"))
    blog_id = Column(Integer, ForeignKey("blogs.blog_id"))
    file_url = Column(String)
    duration = Column(Integer)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="voice_notes")
    blog = relationship("Blog", back_populates="voice_notes")
