import os
import pandas as pd
import pickle

from src.config import DataPreprocessingConfig


class DataPreprocessing:
    def __init__(self, config: DataPreprocessingConfig):
        self.config = config

    def load_data(self):
        df = pd.read_csv(self.config.raw_data_path)
        return df

    def create_target(self, df: pd.DataFrame):
        df[self.config.target_column] = df[self.config.score_columns].mean(axis=1)
        return df

    def drop_score_columns(self, df: pd.DataFrame):
        df.drop(columns=self.config.score_columns, inplace=True)
        return df

    def encode_categorical(self, df: pd.DataFrame):
        from sklearn.preprocessing import OneHotEncoder

        encoder = OneHotEncoder(
            sparse_output=False,
            handle_unknown="ignore"
        )

        encoded_data = encoder.fit_transform(df[self.config.categorical_columns])

        encoded_df = pd.DataFrame(
            encoded_data,
            columns=encoder.get_feature_names_out(self.config.categorical_columns)
        )

        return encoder, encoded_df

    def drop_categorical_columns(self, df: pd.DataFrame):
        df.drop(columns=self.config.categorical_columns, inplace=True)
        return df

    def save_encoder(self, encoder):
        os.makedirs(os.path.dirname(self.config.encoder_path), exist_ok=True)

        with open(self.config.encoder_path, "wb") as f:
            pickle.dump(encoder, f)

    def save_processed_data(self, df: pd.DataFrame):
        os.makedirs(os.path.dirname(self.config.processed_data_path), exist_ok=True)

        df.to_csv(self.config.processed_data_path, index=False)

    def run(self):
        # 1. Load
        df = self.load_data()

        # 2. Create target
        df = self.create_target(df)

        # 3. Drop score columns
        df = self.drop_score_columns(df)

        # 4. Encode
        encoder, encoded_df = self.encode_categorical(df)

        # 5. Drop original categorical columns
        df = self.drop_categorical_columns(df)

        # 6. Combine
        final_df = pd.concat([df.reset_index(drop=True), encoded_df], axis=1)

        # 7. Save artifacts
        self.save_encoder(encoder)
        self.save_processed_data(final_df)

        return final_df