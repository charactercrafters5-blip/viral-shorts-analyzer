"""Engagement Model for tracking video metrics over time"""

from sqlalchemy import Column, String, Integer, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Engagement(Base):
    __tablename__ = "engagements"
    
    id = Column(String, primary_key=True, index=True)
    video_id = Column(String, ForeignKey("videos.id"), nullable=False)
    
    # Metrics at snapshot time
    views = Column(Integer, default=0)
    likes = Column(Integer, default=0)
    comments = Column(Integer, default=0)
    shares_estimate = Column(Integer, default=0)
    
    # Calculated rates
    engagement_rate = Column(Float, nullable=True)
    like_rate = Column(Float, nullable=True)
    comment_rate = Column(Float, nullable=True)
    
    # Timestamp
    snapshot_time = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Relationships
    video = relationship("Video", back_populates="engagements")