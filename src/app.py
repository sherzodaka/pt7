from fastapi import FastAPI
from pydantic import BaseModel, Field
import joblib
import numpy as np

app = FastAPI(title="Power Load Forecast API")
model = joblib.load("reports/model.joblib")

class PowerRequest(BaseModel):
    hour: int = Field(ge=0, le=23)
    dayofweek: int = Field(ge=0, le=6)
    month: int = Field(ge=1, le=12)
    lag_1h: float = Field(gt=0)
    lag_24h: float = Field(gt=0)
    lag_168h: float = Field(gt=0)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(req: PowerRequest):
    x = np.array([[req.hour, req.dayofweek, req.month, req.lag_1h, req.lag_24h, req.lag_168h]])
    pred = float(model.predict(x)[0])
    return {"predicted_load_kw": round(pred, 4)}
