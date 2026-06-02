import re
from typing import List, Dict, Optional, Tuple
from googleapiclient.discovery import build

YOUTUBE_URL_PAT = re.compile(
    r'(?:https?://)?(?:www\.)?(?:youtube\.com/(?:watch\?v=|shorts/)|youtu\.be/)([A-Za-z0-9_\-]{6,})'
)

def parse_video_id(text: str) -> Optional[str]:
    """Extract a YouTube video ID from a full URL or return the ID if provided."""
    if not text:
        return None
    m = YOUTUBE_URL_PAT.search(text.strip())
    if m:
        return m.group(1)
    # If they passed just an ID, do a lightweight sanity check
    if re.match(r'^[A-Za-z0-9_\-]{6,}$', text.strip()):
        return text.strip()
    return None

def fetch_comments(video_id: str, api_key: str, max_comments: int = 200) -> List[Dict]:
    """
    Fetch top-level comments for a given video using YouTube Data API v3.
    Returns a list of dicts with 'author', 'text', 'publishedAt', 'likeCount'.
    """
    youtube = build("youtube", "v3", developerKey=api_key)
    comments: List[Dict] = []
    next_page_token: Optional[str] = None

    while len(comments) < max_comments:
        req = youtube.commentThreads().list(
            part="snippet",
            videoId=video_id,
            maxResults=min(100, max_comments - len(comments)),
            order="relevance",
            textFormat="plainText",
            pageToken=next_page_token
        )
        resp = req.execute()
        for item in resp.get("items", []):
            top = item["snippet"]["topLevelComment"]["snippet"]
            comments.append({
                "author": top.get("authorDisplayName", ""),
                "text": top.get("textDisplay", ""),
                "publishedAt": top.get("publishedAt", ""),
                "likeCount": top.get("likeCount", 0),
            })
            if len(comments) >= max_comments:
                break
        next_page_token = resp.get("nextPageToken")
        if not next_page_token:
            break
    return comments
