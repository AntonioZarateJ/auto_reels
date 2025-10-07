import requests
from .config import settings

GRAPH_BASE = "https://graph.facebook.com"

def create_ig_media_container(video_url, caption):
    url = f"{GRAPH_BASE}/{settings.IG_USER_ID}/media"
    data = {
        "video_url": video_url,
        "caption": caption or "",
        "media_type": "REELS",
        "access_token": settings.META_ACCESS_TOKEN
    }
    r = requests.post(url, data=data)
    r.raise_for_status()
    return r.json().get("id")

def publish_ig_container(creation_id):
    url = f"{GRAPH_BASE}/{settings.IG_USER_ID}/media_publish"
    r = requests.post(url, data={"creation_id": creation_id, "access_token": settings.META_ACCESS_TOKEN})
    r.raise_for_status()
    return r.json()
