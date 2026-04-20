# app/schemas/voice_note.py
from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class VoiceNoteBase(BaseModel):
    file_url: str
    duration: int

class VoiceNoteCreate(VoiceNoteBase):
    user_id: int
    blog_id: int

class VoiceNoteUpdate(VoiceNoteBase):
    file_url: Optional[str] = None
    duration: Optional[int] = None

class VoiceNoteResponse(BaseModel):
    voice_note_id: int
    user_id: int
    blog_id: int
    file_url: str
    duration: int
    created_at: datetime

    class Config:
        orm_mode = True
