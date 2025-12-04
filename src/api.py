from fastapi import FastAPI
import pandas as pd
from src.predictor import load_model

app = FastAPI(title="ERP AI Demand Predictor")

# Uygulama ayağa kalkarken modeli yükle
model = load_model("models/demand_model.pkl")


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/predict/")
def predict_demand(day: int, quantity: int):
    """
    Örnek çağrı:
    http://127.0.0.1:8000/predict/?day=5&quantity=10
    """
    X = pd.DataFrame([[day, quantity]], columns=["day", "quantity"])
    pred = model.predict(X)[0]
    return {"predicted_demand": round(float(pred), 2)}
