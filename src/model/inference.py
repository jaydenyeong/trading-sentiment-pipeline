import joblib
import pandas as pd
import os

MODEL_PATH = "data/models/model.pkl"
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        f"Model file not found at {MODEL_PATH}. Train and save the model first."
    )
model = joblib.load(MODEL_PATH)

def predict_one(features: dict):
    df = pd.DataFrame([features])
    prob = model.predict_proba(df)[0][1]
    direction = "bullish" if prob > 0.5 else "bearish"
    return {"probability": prob, "direction": direction}