import os
import pickle
import pandas as pd

from dataclasses import dataclass
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error


@dataclass
class ModelTrainerConfig:
    processed_data_path: str = "data/processed_data.csv"
    model_path: str = "artifacts/model.pkl"
    test_size: float = 0.2
    random_state: int = 42


class ModelTrainer:
    def __init__(self, config: ModelTrainerConfig):
        self.config = config

    def load_data(self):
        df = pd.read_csv(self.config.processed_data_path)
        return df

    def split_data(self, df: pd.DataFrame):
        X = df.drop(columns=["average_score"])
        y = df["average_score"]

        return train_test_split(
            X, y,
            test_size=self.config.test_size,
            random_state=self.config.random_state
        )

    def train_model(self, X_train, y_train):
        model = RandomForestRegressor(
            n_estimators=100,
            random_state=self.config.random_state
        )
        model.fit(X_train, y_train)
        return model

    def evaluate_model(self, model, X_test, y_test):
        y_pred = model.predict(X_test)

        r2 = r2_score(y_test, y_pred)
        mae = mean_absolute_error(y_test, y_pred)

        print(f"R2 Score: {r2}")
        print(f"MAE: {mae}")

        return r2, mae

    def save_model(self, model):
        os.makedirs(os.path.dirname(self.config.model_path), exist_ok=True)

        with open(self.config.model_path, "wb") as f:
            pickle.dump(model, f)

    def run(self):
        # 1. Load
        df = self.load_data()

        # 2. Split
        X_train, X_test, y_train, y_test = self.split_data(df)

        # 3. Train
        model = self.train_model(X_train, y_train)

        # 4. Evaluate
        self.evaluate_model(model, X_test, y_test)

        # 5. Save
        self.save_model(model)

        print("Model training completed and saved.")

        return model