import json
import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_percentage_error
from train import make_features

if __name__ == "__main__":
    df = pd.read_csv("data/power_data.csv")
    df_feat = make_features(df)
    n = len(df_feat)
    test_df = df_feat.iloc[int(n * 0.8):].copy()

    features = ["hour", "dayofweek", "month", "lag_1h", "lag_24h", "lag_168h"]
    model = joblib.load("reports/model.joblib")
    preds = model.predict(test_df[features])
    y_true = test_df["global_active_power"].values

    mape = mean_absolute_percentage_error(y_true, preds) * 100

    # Срез по дням недели (разброс MAPE)
    test_df["pred"] = preds
    slice_mapes = test_df.groupby("dayofweek").apply(
        lambda g: mean_absolute_percentage_error(g["global_active_power"], g["pred"]) * 100
    )
    slice_spread = float(slice_mapes.max() - slice_mapes.min())

    metrics = {
        "mape": round(float(mape), 3),
        "slice_spread_pp": round(slice_spread, 3)
    }
    with open("reports/metrics.json", "w") as f:
        json.dump(metrics, f, indent=2)
    print("Метрики сохранены:", metrics)
