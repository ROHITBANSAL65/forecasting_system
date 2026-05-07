import pandas as pd
from app.features.feature_engineering import create_features

def run_training_pipeline(path):
    df = pd.read_excel(path)

    df['date'] = pd.to_datetime(df['date'])

    df = create_features(df)

    return {
        "status": "training_complete",
        "rows_processed": len(df)
    }