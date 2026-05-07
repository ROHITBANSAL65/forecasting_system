from prophet import Prophet

class ProphetModel:

    def build_model(self):
        model = Prophet()
        model.add_country_holidays(country_name='IN')
        return model