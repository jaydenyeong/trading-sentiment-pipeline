from reddit_client import RedditClient, get_reddit_client
import pandas as pd
from datetime import datetime

def fetch_reddit_posts(subreddit, start_date, end_date, limit=100):
    reddit = get_reddit_client()
    posts = reddit.subreddit(subreddit).new(limit=limit)

    rows = []
    for p in posts:
        rows.append({
            'id': p.id,
            'title': p.title,
            'selftext': p.selftext,
            'created_utc': p.created_utc,
            'ups': p.ups
        })

    df = pd.DataFrame(rows)
    df['timestamp'] = pd.to_datetime(df['created_utc'], unit='s')
    return df