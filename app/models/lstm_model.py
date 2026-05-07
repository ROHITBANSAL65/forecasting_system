from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout

class LSTMForecastModel:

    def build_model(self):
        model = Sequential([
            LSTM(64, return_sequences=True, input_shape=(30,1)),
            Dropout(0.2),
            LSTM(32),
            Dense(1)
        ])

        model.compile(
            optimizer='adam',
            loss='mse'
        )

        return model