from xgboost import XGBRegressor

class XGBoostForecastModel:

    def build_model(self):
        return XGBRegressor(
            n_estimators=500,
            learning_rate=0.05,
            max_depth=6,
            objective='reg:squarederror'
        )