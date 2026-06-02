import re
import html
from typing import List

URL_PAT = re.compile(r'(https?://\S+|www\.\S+)')
MENTION_PAT = re.compile(r'@\w+')
HASHTAG_PAT = re.compile(r'#\w+')
EMOJI_PAT = re.compile(
    "["
    "\U0001F600-\U0001F64F"  # emoticons
    "\U0001F300-\U0001F5FF"  # symbols & pictographs
    "\U0001F680-\U0001F6FF"  # transport & map symbols
    "\U0001F1E0-\U0001F1FF"  # flags
    "]+", flags=re.UNICODE
)

def basic_clean(text: str) -> str:
    """Basic cleaning: unescape HTML, remove URLs/mentions/hashtags/emojis, trim whitespace."""
    if not text:
        return ""
    x = html.unescape(text)
    x = URL_PAT.sub("", x)
    x = MENTION_PAT.sub("", x)
    x = HASHTAG_PAT.sub("", x)
    x = EMOJI_PAT.sub("", x)
    x = x.replace("\n", " ").replace("\r", " ")
    x = re.sub(r'[^A-Za-z0-9\s\.\,\!\?\']', ' ', x)
    x = re.sub(r'\s{2,}', ' ', x).strip().lower()
    return x
