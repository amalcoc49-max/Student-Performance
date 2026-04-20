from kaggle.api.kaggle_api_extended import KaggleApi

from src.config import DataConfig
from src.utils.common import create_directory


class DataIngestion:
    def __init__(self, config: DataConfig):
        self.config = config

    def download_data(self):
        create_directory(self.config.download_dir)

        api = KaggleApi()
        api.authenticate()

        api.dataset_download_files(
            self.config.dataset_name,
            path=self.config.download_dir,
            unzip=True
        )