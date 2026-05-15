"""
linkedin.py — Stub API LinkedIn
Publier un post, récupérer les analytics d'une organisation.
"""
from ._common import get_env, http_post, http_get


BASE_URL = "https://api.linkedin.com/v2"


def get_headers() -> dict:
    return {
        "Authorization": f"Bearer {get_env('LINKEDIN_ACCESS_TOKEN')}",
        "Content-Type": "application/json",
        "X-Restli-Protocol-Version": "2.0.0",
    }


def publish_post(author_urn: str, text: str, visibility: str = "PUBLIC") -> dict:
    """
    Publie un post texte sur LinkedIn.
    author_urn : ex "urn:li:person:XXXXXXX" ou "urn:li:organization:XXXXXXX"
    """
    payload = {
        "author": author_urn,
        "lifecycleState": "PUBLISHED",
        "specificContent": {
            "com.linkedin.ugc.ShareContent": {
                "shareCommentary": {"text": text},
                "shareMediaCategory": "NONE",
            }
        },
        "visibility": {"com.linkedin.ugc.MemberNetworkVisibility": visibility},
    }
    return http_post(f"{BASE_URL}/ugcPosts", get_headers(), payload)


def get_organization_analytics(org_id: str, start_ms: int, end_ms: int) -> dict:
    """
    Récupère les analytics d'une page organisation.
    start_ms / end_ms : timestamps en millisecondes.
    """
    params = {
        "q": "organizationalEntity",
        "organizationalEntity": f"urn:li:organization:{org_id}",
        "timeIntervals.timeGranularityType": "DAY",
        "timeIntervals.timeRange.start": start_ms,
        "timeIntervals.timeRange.end": end_ms,
    }
    return http_get(
        f"{BASE_URL}/organizationalEntityShareStatistics",
        get_headers(),
        params,
    )
