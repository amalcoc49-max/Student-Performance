from src.config import DataPreprocessingConfig
from src.components.data_preprocessing import DataPreprocessing


class DataPreprocessingPipeline:
    def __init__(self):
        self.config = DataPreprocessingConfig()

    def run(self):
        preprocessing = DataPreprocessing(self.config)
        final_df = preprocessing.run()
        print("Data preprocessing completed successfully.")
        return final_df


if __name__ == "__main__":
    pipeline = DataPreprocessingPipeline()
    pipeline.run()