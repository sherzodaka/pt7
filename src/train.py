import pandas as pd
import numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor
import joblib
import os

def make_features(df):
    df = df.copy()
    df["lag_1h"] = df["global_active_power"].shift(1)
    df["lag_24h"] = df["global_active_power"].shift(24)
    df["lag_168h"] = df["global_active_power"].shift(168)
    return df.dropna()

if __name__ == "__main__":
    df = pd.read_csv("data/power_data.csv")
    df_feat = make_features(df)

    # Хронологическое разбиение 60/20/20
    n = len(df_feat)
    train_end = int(n * 0.6)
    val_end = int(n * 0.8)

    train_df = df_feat.iloc[:train_end]
    features = ["hour", "dayofweek", "month", "lag_1h", "lag_24h", "lag_168h"]

    model = HistGradientBoostingRegressor(max_iter=100, random_state=42)
    model.fit(train_df[features], train_df["global_active_power"])

    os.makedirs("reports", exist_ok=True)
    joblib.dump(model, "reports/model.joblib")
    print("Модель обучена и сохранена в reports/model.joblib")
