import pandas as pd
import holidays

def create_features(df):
    df['lag_1'] = df['sales'].shift(1)
    df['lag_7'] = df['sales'].shift(7)
    df['lag_30'] = df['sales'].shift(30)

    df['rolling_mean_7'] = df['sales'].rolling(7).mean()
    df['rolling_std_7'] = df['sales'].rolling(7).std()

    df['month'] = df.index.month
    df['day_of_week'] = df.index.dayofweek

    india_holidays = holidays.India()

    df['is_holiday'] = df.index.map(
        lambda x: 1 if x in india_holidays else 0
    )

    return df.dropna()