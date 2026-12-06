import numpy as np
import pandas as pd
import os

def generate_synthetic_power_data(n_hours=30000, seed=42):
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2022-01-01", periods=n_hours, freq="h")
    hour = dates.hour
    dayofweek = dates.dayofweek
    month = dates.month

    # Базовый профиль нагрузки + сезонность + шум
    base = 1.5 + 0.8 * np.sin(2 * np.pi * hour / 24) + 0.3 * np.cos(2 * np.pi * month / 12)
    weekend_effect = np.where(dayofweek >= 5, -0.2, 0.1)
    load = np.clip(base + weekend_effect + rng.normal(0, 0.08, n_hours), 0.2, 10.0)

    df = pd.DataFrame({
        "timestamp": dates,
        "global_active_power": load,
        "hour": hour,
        "dayofweek": dayofweek,
        "month": month
    })
    return df

def run_gate1(df):
    assert not df["timestamp"].duplicated().any(), "Обнаружены дубликаты временных меток"
    assert (df["global_active_power"] > 0).all(), "Обнаружены неположительные значения нагрузки"
    missing_ratio = df.isna().mean().max()
    assert missing_ratio <= 0.05, f"Доля пропусков {missing_ratio:.2%} превышает порог 5%"
    print(f"Gate 1 PASS: {len(df)} строк, пропусков {missing_ratio:.2%}")

if __name__ == "__main__":
    os.makedirs("data", exist_ok=True)
    df = generate_synthetic_power_data()
    run_gate1(df)
    df.to_csv("data/power_data.csv", index=False)
