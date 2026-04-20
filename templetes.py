import os
from pathlib import Path

# Project name (change if needed)
project_name = "src"

# List of files to create
list_of_files = [
    f"{project_name}/__init__.py",

    # Core modules
    f"{project_name}/config.py",

    # Components
    f"{project_name}/components/__init__.py",
    f"{project_name}/components/data_ingestion.py",
    f"{project_name}/components/data_transformation.py",
    f"{project_name}/components/model_trainer.py",

    # Pipelines
    f"{project_name}/pipelines/__init__.py",
    f"{project_name}/pipelines/training_pipeline.py",
    f"{project_name}/pipelines/prediction_pipeline.py",

    # Utils
    f"{project_name}/utils/__init__.py",
    f"{project_name}/utils/logger.py",
    f"{project_name}/utils/exception.py",
    f"{project_name}/utils/utils.py",

    # Root level files
    "requirements.txt",
    "setup.py",
    ".gitignore",
    "README.md"
]

# Create directories and files
for filepath in list_of_files:
    filepath = Path(filepath)

    filedir, filename = os.path.split(filepath)

    # Create directory if not exists
    if filedir != "":
        os.makedirs(filedir, exist_ok=True)

    # Create file if not exists or empty
    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, "w") as f:
            pass
    else:
        print(f"{filename} already exists")

print("Project structure created successfully!")