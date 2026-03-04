import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense, Dropout

class FloodPredictor:
    def __init__(self, sequence_length=30):
        self.sequence_length = sequence_length
        self.model = self._build_model()

    def _build_model(self):
        model = Sequential([
            LSTM(50, return_sequences=True, input_shape=(self.sequence_length, 3)),
            Dropout(0.2),
            LSTM(50, return_sequences=False),
            Dropout(0.2),
            Dense(25, activation='relu'),
            Dense(1, activation='sigmoid') # Probability of flood
        ])
        model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
        return model

    def train(self, X_train, y_train, epochs=10, batch_size=32):
        """
        X_train: (samples, 30, 3) -> features: [rainfall, temp, discharge]
        y_train: (samples, 1) -> flood event (0 or 1)
        """
        return self.model.fit(X_train, y_train, epochs=epochs, batch_size=batch_size, validation_split=0.2)

    def predict(self, recent_data):
        """
        recent_data: (1, 30, 3)
        """
        return self.model.predict(recent_data)

    def save_model(self, path='ml/models/flood_lstm.h5'):
        self.model.save(path)
        print(f"Model saved to {path}")

if __name__ == "__main__":
    # Example usage with mock data
    predictor = FloodPredictor()
    # Mock training data: 100 samples, 30 days history, 3 features
    X_mock = np.random.rand(100, 30, 3)
    y_mock = np.random.randint(0, 2, size=(100, 1))
    
    print("Starting mock training...")
    predictor.train(X_mock, y_mock, epochs=2)
    predictor.save_model()
