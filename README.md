# YouTube Comment Sentiment Analysis (Streamlit + VADER)

Analyze YouTube video comments (fetched via YouTube Data API v3) for sentiment: Positive, Neutral, Negative.

## Features
- Paste any YouTube URL or Video ID
- Fetch comments via YouTube Data API v3 (top-level; can expand to replies)
- Clean & preprocess text
- Classify sentiment with **VADER** (rule-based, great for social media text)
- Visualize sentiment distribution with **matplotlib** (no seaborn)
- Export analyzed comments to CSV

## Quick Start
1. **Create a virtual environment** (recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set API Key** (either approach):
   - Create a `.env` file at project root:
     ```bash
     echo "YOUTUBE_API_KEY=YOUR_API_KEY_HERE" > .env
     ```
   - Or provide the key directly in the Streamlit UI when running the app.

4. **Run the app**:
   ```bash
   streamlit run app.py
   ```

5. **In the app**:
   - Enter a YouTube URL (e.g., https://www.youtube.com/watch?v=dQw4w9WgXcQ) or a Video ID
   - Choose how many comments to fetch
   - Click **Fetch & Analyze**

## Notes
- This project uses VADER from `vaderSentiment`. No model training is required.
- For large volumes or channel-wide analysis, consider adding pagination loops and quotas.
- Be mindful of API quotas: commentThreads.list consumes quota per call.

## Project Structure
```
youtube-sentiment/
│── app.py
│── requirements.txt
│── README.md
│── .env              # optional, not committed
│── data/
│   └── (generated CSVs here)
└── src/
    ├── fetch_comments.py
    ├── preprocess.py
    └── sentiment.py
```

## License
MIT
