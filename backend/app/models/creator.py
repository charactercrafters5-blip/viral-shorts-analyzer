"""Creator Model"""

from sqlalchemy import Column, String, Integer, Float, DateTime, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Creator(Base):
    __tablename__ = "creators"
    
    id = Column(String, primary_key=True, index=True)  # YouTube Channel ID
    username = Column(String, unique=True, nullable=False, index=True)
    channel_name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    
    # Channel stats
    subscriber_count = Column(Integer, default=0)
    total_videos = Column(Integer, default=0)
    total_views = Column(Integer, default=0)
    avg_engagement_rate = Column(Float, nullable=True)
    
    # Profile
    profile_image_url = Column(String, nullable=True)
    channel_url = Column(String, nullable=True)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    videos = relationship("Video", back_populates="creator", cascade="all, delete-orphan")