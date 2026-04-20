from src.config import DataConfig
from src.components.data_ingestion import DataIngestion


# Direct execution
config = DataConfig()
ingestion = DataIngestion(config)
ingestion.download_data()