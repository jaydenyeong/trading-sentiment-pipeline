from fastapi import FastAPI
from src.model.inference import predict_one

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(data: dict):
    return predict_one(data)


