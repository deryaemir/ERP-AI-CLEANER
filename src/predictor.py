import os
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib


def train_predictor(df: pd.DataFrame, model_path: str = "models/demand_model.pkl"):
    """
    Basit talep tahmin modeli:
    - date sütunundan 'day' özelliğini çıkarır
    - quantity'yi bir gün sonrasını tahmin edecek şekilde kaydırır
    """
    if "date" not in df.columns or "quantity" not in df.columns:
        raise ValueError("DataFrame'de 'date' ve 'quantity' kolonları olmalı.")

    # Feature engineering
    df = df.copy()
    df["day"] = df["date"].dt.day

    X = df[["day", "quantity"]]
    # Yarınki quantity'yi tahmin etmeye çalışalım
    y = df["quantity"].shift(-1)
    y = y.fillna(method="ffill")

    model = RandomForestRegressor(random_state=42)
    model.fit(X, y)

    # models klasörü yoksa oluştur
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    joblib.dump(model, model_path)

    return model


def load_model(model_path: str = "models/demand_model.pkl"):
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model bulunamadı: {model_path}. Önce train.py'ı çalıştır.")
    return joblib.load(model_path)
