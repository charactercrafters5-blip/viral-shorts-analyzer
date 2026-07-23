"""YouTube API Integration Service"""

import requests
from app.config import settings
import logging

logger = logging.getLogger(__name__)

class YouTubeService:
    """Service for YouTube API interactions"""
    
    def __init__(self):
        self.api_key = settings.YOUTUBE_API_KEY
        self.base_url = settings.YOUTUBE_API_BASE_URL
    
    def get_video_stats(self, video_id: str) -> dict:
        """Get video statistics from YouTube"""
        if not self.api_key:
            logger.warning("YouTube API key not configured")
            return {}
        
        try:
            url = f"{self.base_url}/videos"
            params = {
                "id": video_id,
                "part": "statistics,snippet,contentDetails",
                "key": self.api_key
            }
            response = requests.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Error fetching video stats: {e}")
            return {}
    
    def get_channel_stats(self, channel_id: str) -> dict:
        """Get channel statistics from YouTube"""
        if not self.api_key:
            logger.warning("YouTube API key not configured")
            return {}
        
        try:
            url = f"{self.base_url}/channels"
            params = {
                "id": channel_id,
                "part": "statistics,snippet",
                "key": self.api_key
            }
            response = requests.get(url, params=params)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"Error fetching channel stats: {e}")
            return {}