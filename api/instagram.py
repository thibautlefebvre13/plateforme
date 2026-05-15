"""
instagram.py — Stub API Instagram Graph
"""
from ._common import get_env, http_get, http_post


BASE_URL = "https://graph.facebook.com/v19.0"


def get_media_insights(media_id: str) -> dict:
    params = {
        "fields": "impressions,reach,engagement,saved,shares",
        "access_token": get_env("INSTAGRAM_ACCESS_TOKEN"),
    }
    return http_get(f"{BASE_URL}/{media_id}/insights", {}, params)


def get_account_insights(period: str = "day") -> dict:
    account_id = get_env("INSTAGRAM_BUSINESS_ACCOUNT_ID")
    params = {
        "metric": "impressions,reach,follower_count,profile_views",
        "period": period,
        "access_token": get_env("INSTAGRAM_ACCESS_TOKEN"),
    }
    return http_get(f"{BASE_URL}/{account_id}/insights", {}, params)


def create_post(image_url: str, caption: str) -> dict:
    """Crée un post image (2 étapes : container → publish)."""
    account_id = get_env("INSTAGRAM_BUSINESS_ACCOUNT_ID")
    token = get_env("INSTAGRAM_ACCESS_TOKEN")
    
    # Étape 1 : créer le container média
    container = http_post(
        f"{BASE_URL}/{account_id}/media",
        {},
        {"image_url": image_url, "caption": caption, "access_token": token},
    )
    
    # Étape 2 : publier
    return http_post(
        f"{BASE_URL}/{account_id}/media_publish",
        {},
        {"creation_id": container["id"], "access_token": token},
    )
