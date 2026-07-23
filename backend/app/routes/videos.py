"""Video Routes"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.video_schema import VideoCreate, VideoResponse

router = APIRouter()

@router.get("/", response_model=List[VideoResponse])
async def list_videos(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    """List all analyzed videos"""
    return {"message": "Videos endpoint"}

@router.post("/analyze")
async def analyze_video(youtube_url: str, db: Session = Depends(get_db)):
    """Analyze a new YouTube video"""
    return {"message": "Analyzing video", "url": youtube_url}

@router.get("/{video_id}")
async def get_video(video_id: str, db: Session = Depends(get_db)):
    """Get video details"""
    return {"message": "Getting video", "video_id": video_id}

@router.get("/{video_id}/engagement")
async def get_engagement(video_id: str, db: Session = Depends(get_db)):
    """Get engagement metrics for a video"""
    return {"message": "Getting engagement", "video_id": video_id}