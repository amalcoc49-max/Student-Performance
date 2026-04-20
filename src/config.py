
from typing import List
from dataclasses import dataclass

@dataclass
class DataConfig:
    dataset_name: str = "spscientist/students-performance-in-exams"
    download_dir: str = "data"
    file_name: str = "StudentsPerformance.csv"




@dataclass
class DataPreprocessingConfig:
    # Columns
    target_column: str = "average_score"
    numerical_columns: List[str] = None
    categorical_columns: List[str] = None

    # Score columns (to create target)
    score_columns: List[str] = None

    # File paths
    raw_data_path: str = "data/StudentsPerformance.csv"
    processed_data_path: str = "data/processed_data.csv"
    encoder_path: str = "artifacts/encoder.pkl"

    def __post_init__(self):
        self.score_columns = ["math score", "reading score", "writing score"]
        
        self.categorical_columns = [
            "gender",
            "race/ethnicity",
            "parental level of education",
            "lunch",
            "test preparation course"
        ]

        # After preprocessing → only encoded features remain (no numerical input features here)
        self.numerical_columns = []  