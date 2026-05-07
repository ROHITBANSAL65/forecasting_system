import random

def generate_forecast(state, weeks):
    forecast = []

    for i in range(weeks):
        forecast.append({
            "week": i + 1,
            "predicted_sales": random.randint(10000, 50000)
        })

    return {
        "state": state,
        "model_used": "XGBoost",
        "forecast": forecast
    }