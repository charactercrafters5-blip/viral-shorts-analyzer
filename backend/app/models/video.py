"""Video Model"""

from sqlalchemy import Column, String, Integer, Float, DateTime, Text, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Video(Base):
    __tablename__ = "videos"
    
    id = Column(String, primary_key=True, index=True)
    youtube_id = Column(String, unique=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    channel_id = Column(String, ForeignKey("creators.id"), nullable=False)
    
    # Metadata
    duration_seconds = Column(Integer, nullable=True)
    upload_date = Column(DateTime, nullable=True)
    
    # Engagement metrics
    view_count = Column(Integer, default=0)
    like_count = Column(Integer, default=0)
    comment_count = Column(Integer, default=0)
    share_estimate = Column(Integer, default=0)
    
    # Analysis
    virality_score = Column(Float, nullable=True)  # 0-100
    is_viral = Column(Boolean, default=False)
    
    # Tags and trends
    hashtags = Column(String, nullable=True)  # Comma-separated
    trending_topic = Column(String, nullable=True)
    music_used = Column(String, nullable=True)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    creator = relationship("Creator", back_populates="videos")
    engagements = relationship("Engagement", back_populates="video", cascade="all, delete-orphan")