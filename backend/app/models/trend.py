"""Trend Model"""

from sqlalchemy import Column, String, Integer, Float, DateTime, Text, Enum
from datetime import datetime
from app.database import Base
import enum

class TrendType(enum.Enum):
    """Trend types"""
    HASHTAG = "hashtag"
    TOPIC = "topic"
    MUSIC = "music"
    KEYWORD = "keyword"
    EDITING_STYLE = "editing_style"

class Trend(Base):
    __tablename__ = "trends"
    
    id = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    trend_type = Column(Enum(TrendType), nullable=False)
    
    # Metrics
    popularity_score = Column(Float, default=0)  # 0-100
    videos_using = Column(Integer, default=0)
    total_views = Column(Integer, default=0)
    avg_engagement_rate = Column(Float, nullable=True)
    
    # Timeline
    first_seen = Column(DateTime, default=datetime.utcnow)
    last_seen = Column(DateTime, default=datetime.utcnow)
    peak_date = Column(DateTime, nullable=True)
    
    # Description
    description = Column(Text, nullable=True)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)