"""Video Schemas"""

from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class VideoCreate(BaseModel):
    """Create video schema"""
    youtube_url: str
    title: Optional[str] = None
    description: Optional[str] = None

class VideoResponse(BaseModel):
    """Video response schema"""
    id: str
    youtube_id: str
    title: str
    view_count: int
    like_count: int
    virality_score: Optional[float]
    is_viral: bool
    created_at: datetime
    
    class Config:
        from_attributes = True