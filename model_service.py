import joblib
import pandas as pd
import numpy as np
from tensorflow.keras.models import load_model

@staticmethod
def _clip_score(x: float) -> float:
    return float(np.clip(x, 0, 100))

def load_artifacts():
    model = load_model("ann_exam_score_model.keras")
    scaler = joblib.load("scaler.pkl")
    feature_columns = joblib.load("feature_columns.pkl")
    return model, scaler, feature_columns

def predict_score(model, scaler, feature_columns, raw: dict) -> float:
    input_raw = pd.DataFrame([raw])
    X_input = pd.get_dummies(input_raw, drop_first=True)
    X_input = X_input.reindex(columns=feature_columns, fill_value=0)
    X_scaled = scaler.transform(X_input.values)
    pred = model.predict(X_scaled, verbose=0).flatten()[0]
    return _clip_score(pred)
