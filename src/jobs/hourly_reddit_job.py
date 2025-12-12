from reddit.fetch_posts import fetch_reddit_posts
from sentiment.apply_sentiment import compute_sentiment

def run():
    df = fetch_reddit_posts()
    hourly_sent = compute_sentiment(df)
    hourly_sent.to_parquet("data/clean/sentiment/sentiment_hourly.parquet")
    print("Reddit sentiment updated.")
