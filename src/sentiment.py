from typing import List, Dict
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

_analyzer = SentimentIntensityAnalyzer()

def label_from_compound(score: float, pos_thresh: float = 0.05, neg_thresh: float = -0.05) -> str:
    if score >= pos_thresh:
        return "Positive"
    if score <= neg_thresh:
        return "Negative"
    return "Neutral"

def analyze(comments: List[Dict]) -> List[Dict]:
    """
    Accepts a list of dicts (with 'text' and possibly other fields).
    Adds 'compound', 'pos','neu','neg', and 'label' to each row and returns the list.
    """
    out = []
    for c in comments:
        text = c.get("clean_text") or c.get("text") or ""
        vs = _analyzer.polarity_scores(text)
        c = {**c}
        c.update({
            "compound": vs["compound"],
            "pos": vs["pos"],
            "neu": vs["neu"],
            "neg": vs["neg"],
            "label": label_from_compound(vs["compound"]),
        })
        out.append(c)
    return out
