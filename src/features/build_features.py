import pandas as pd
from technical_indicators import add_rsi

def build_features(sentiment_df, price_df):
    df = price_df.merge(sentiment_df, on="time_stamp", how="left")

    df = add_rsi(df)

    # Fill missing sentiment (quiet reddit hours)
    df["sentiment"].fillna(0,inplace=True)
    df["post_count"].fillna(0,inplace=True)

    # Target: next hour price change
    df["future_close"] = df["close"].shift(-1)
    df["target"] = (df["future_close"] > df["close"]).astype(int)

    df.dropna(inplace=True)

    return df