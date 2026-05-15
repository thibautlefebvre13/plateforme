"""
youtube.py — Stub API YouTube Data v3
"""
from ._common import get_env, http_get


BASE_URL = "https://www.googleapis.com/youtube/v3"


def get_headers() -> dict:
    return {"Authorization": f"Bearer {get_env('GOOGLE_REFRESH_TOKEN')}"}


def get_channel_analytics(channel_id: str, start_date: str, end_date: str) -> dict:
    """Analytics YouTube via YouTube Analytics API."""
    params = {
        "ids": f"channel=={channel_id}",
        "startDate": start_date,  # YYYY-MM-DD
        "endDate": end_date,
        "metrics": "views,estimatedMinutesWatched,averageViewDuration,subscribersGained",
        "key": get_env("YOUTUBE_API_KEY"),
    }
    return http_get("https://youtubeanalytics.googleapis.com/v2/reports", get_headers(), params)


def get_video_details(video_id: str) -> dict:
    params = {
        "part": "statistics,snippet",
        "id": video_id,
        "key": get_env("YOUTUBE_API_KEY"),
    }
    return http_get(f"{BASE_URL}/videos", {}, params)
