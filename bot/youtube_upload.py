"""
YouTube'ga video yuklash moduli.

Kerakli muhit o'zgaruvchilari:
  YOUTUBE_CLIENT_ID
  YOUTUBE_CLIENT_SECRET
  YOUTUBE_REFRESH_TOKEN   (get_youtube_token.py orqali olinadi)

Kerakli paketlar:
  pip install google-api-python-client google-auth google-auth-oauthlib
"""

import os
from typing import Optional

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

TOKEN_URI = "https://oauth2.googleapis.com/token"
SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]


def _credentials() -> Credentials:
    creds = Credentials(
        token=None,
        refresh_token=os.environ["YOUTUBE_REFRESH_TOKEN"],
        token_uri=TOKEN_URI,
        client_id=os.environ["YOUTUBE_CLIENT_ID"],
        client_secret=os.environ["YOUTUBE_CLIENT_SECRET"],
        scopes=SCOPES,
    )
    return creds


def upload_video(
    file_path: str,
    title: str,
    description: str = "",
    tags: Optional[list[str]] = None,
    privacy: str = "private",  # "private" | "unlisted" | "public"
    category_id: str = "22",  # 22 = People & Blogs
) -> str:
    """Videoni yuklaydi va video ID sini qaytaradi."""
    if privacy not in ("private", "unlisted", "public"):
        raise ValueError("privacy: private, unlisted yoki public bo'lishi kerak")

    youtube = build("youtube", "v3", credentials=_credentials(), cache_discovery=False)

    body = {
        "snippet": {
            "title": title[:100],
            "description": description[:5000],
            "tags": tags or [],
            "categoryId": category_id,
        },
        "status": {
            "privacyStatus": privacy,
            "selfDeclaredMadeForKids": False,
        },
    }

    media = MediaFileUpload(file_path, chunksize=-1, resumable=True)
    request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)

    response = None
    while response is None:
        _, response = request.next_chunk()

    return response["id"]


def set_thumbnail(video_id: str, image_path: str) -> None:
    """Video muqovasini (thumbnail) o'rnatadi. JPG/PNG, 2MB gacha."""
    youtube = build("youtube", "v3", credentials=_credentials(), cache_discovery=False)
    youtube.thumbnails().set(
        videoId=video_id,
        media_body=MediaFileUpload(image_path),
    ).execute()
