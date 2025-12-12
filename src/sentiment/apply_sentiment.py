import pandas as pd
from sentiment_model import SentimentModel

def compute_sentiment(df):
    model = SentimentModel()

    df["full_text"] = df["title"] + " " + df["selftext"]
    df["sentiment"] = df["full_text"].apply(model.model_score)
    hourly = df.resample("1H", on="time_stamp").agg({
        "sentiment": "mean",
        "id": "count"
    })

    hourly.rename(columns={"id": "post_count"}, inplace=True)
    return hourly