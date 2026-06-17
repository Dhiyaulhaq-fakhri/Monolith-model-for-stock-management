import joblib

deadstock_model = joblib.load(
    "models/deadstock_model.pkl"
)

forecast_model = joblib.load(
    "models/forecast_model.pkl"
)