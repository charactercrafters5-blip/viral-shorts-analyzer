"""Creator Routes"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db

router = APIRouter()

@router.get("/")
async def list_creators(db: Session = Depends(get_db)):
    """List all tracked creators"""
    return {"message": "Creators list"}

@router.post("/add")
async def add_creator(channel_id: str, db: Session = Depends(get_db)):
    """Add a creator to track"""
    return {"message": "Creator added", "channel_id": channel_id}

@router.get("/{creator_id}/stats")
async def get_creator_stats(creator_id: str, db: Session = Depends(get_db)):
    """Get creator statistics"""
    return {"message": "Creator stats", "creator_id": creator_id}

@router.get("/{creator_id}/comparison")
async def compare_creators(creator_id: str, compare_with: str = None, db: Session = Depends(get_db)):
    """Compare creator with others"""
    return {"message": "Comparison", "creator_id": creator_id}