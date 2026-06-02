import os
import io
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from dotenv import load_dotenv

from src.fetch_comments import fetch_comments, parse_video_id
from src.preprocess import basic_clean
from src.sentiment import analyze

load_dotenv()

st.set_page_config(page_title="YouTube Comment Sentiment", page_icon="🎬", layout="wide")
st.title("🎬 YouTube Comment Sentiment Analysis")

with st.sidebar:
    st.header("API & Options")
    api_key = st.text_input("YouTube API Key", value=os.getenv("YOUTUBE_API_KEY", ""), type="password")
    max_comments = st.slider("Max comments to fetch", min_value=50, max_value=1000, value=300, step=50)
    st.caption("Tip: Add `YOUTUBE_API_KEY` to a `.env` file so you don't retype it.")

url_or_id = st.text_input("Paste YouTube URL or Video ID")
go = st.button("Fetch & Analyze", type="primary")

@st.cache_data(show_spinner=False)
def _analyze(video_id: str, api_key: str, max_comments: int):
    raw = fetch_comments(video_id, api_key, max_comments=max_comments)
    for r in raw:
        r["clean_text"] = basic_clean(r["text"])
    enriched = analyze(raw)
    df = pd.DataFrame(enriched)
    return df

def plot_distribution(df: pd.DataFrame):
    # bar plot of label counts
    counts = df["label"].value_counts().reindex(["Positive","Neutral","Negative"]).fillna(0)
    fig = plt.figure()  # separate plot, no style or color specified
    counts.plot(kind="bar")
    plt.title("Sentiment Distribution")
    plt.xlabel("Label")
    plt.ylabel("Count")
    st.pyplot(fig, clear_figure=True)

def plot_compound_hist(df: pd.DataFrame):
    fig = plt.figure()
    df["compound"].plot(kind="hist", bins=20)
    plt.title("Compound Score Histogram")
    plt.xlabel("Compound")
    plt.ylabel("Frequency")
    st.pyplot(fig, clear_figure=True)

if go:
    if not api_key:
        st.error("Please provide a YouTube API key.")
    else:
        video_id = parse_video_id(url_or_id)
        if not video_id:
            st.error("Could not parse a valid YouTube video ID from your input.")
        else:
            with st.spinner("Fetching comments and analyzing sentiment..."):
                df = _analyze(video_id, api_key, max_comments)
            st.success(f"Fetched {len(df)} comments.")
            st.dataframe(df[["author","text","clean_text","publishedAt","likeCount","label","compound","pos","neu","neg"]], use_container_width=True)

            col1, col2 = st.columns(2)
            with col1:
                plot_distribution(df)
            with col2:
                plot_compound_hist(df)

            # download CSV
            csv = df.to_csv(index=False).encode("utf-8")
            st.download_button("Download CSV", data=csv, file_name=f"{video_id}_sentiment.csv", mime="text/csv")

            st.caption("Powered by YouTube Data API v3 + VADER Sentiment. No seaborn styling, pure matplotlib.")
else:
    st.info("Enter a YouTube URL/ID, set your API key, then click **Fetch & Analyze**.")
