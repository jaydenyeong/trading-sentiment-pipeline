import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

def train_model(df):
    features = ["close", "volume", "rsi", "sentiment", "post_count"]
    x = df[features]
    y = df["target"]

    X_train, X_test, y_train, y_test = train_test_split(
        x, y, test_size=0.2, shuffle=False
    )

    model = RandomForestClassifier(n_estimators=200)
    model.fit(X_train, y_train)

    os.makedirs("data/models", exist_ok=True)
    joblib.dump(model, "data/models/model.pkl")
    print("Model saved to data/models/model.pkl")