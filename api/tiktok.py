"""
tiktok.py — Stub API TikTok Content Posting
"""
from ._common import get_env, http_post, http_get


def get_headers() -> dict:
    return {
        "Authorization": f"Bearer {get_env('TIKTOK_ACCESS_TOKEN')}",
        "Content-Type": "application/json",
    }


def get_video_analytics(video_id: str) -> dict:
    payload = {
        "filters": {"video_ids": [video_id]},
        "fields": ["view_count", "like_count", "comment_count", "share_count", "play_duration"],
    }
    return http_post(
        "https://open.tiktokapis.com/v2/video/query/",
        get_headers(),
        payload,
    )


def get_account_analytics(start_date: str, end_date: str) -> dict:
    payload = {
        "date_dimension": "day",
        "start_date": start_date,
        "end_date": end_date,
        "metrics": ["video_views", "profile_views", "likes", "followers", "shares"],
    }
    return http_post(
        "https://open.tiktokapis.com/v2/research/adlib/ad/query/",
        get_headers(),
        payload,
    )
