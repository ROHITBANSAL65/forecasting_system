from statsmodels.tsa.statespace.sarimax import SARIMAX

class ARIMAModel:

    def build_model(self, train):
        model = SARIMAX(
            train,
            order=(1,1,1),
            seasonal_order=(1,1,1,7)
        )

        return model.fit(disp=False)