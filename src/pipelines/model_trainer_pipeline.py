from src.components.model_trainer import ModelTrainer, ModelTrainerConfig


class ModelTrainerPipeline:
    def __init__(self):
        self.config = ModelTrainerConfig()

    def run(self):
        trainer = ModelTrainer(self.config)
        trainer.run()
        print("Model training pipeline completed.")


if __name__ == "__main__":
    pipeline = ModelTrainerPipeline()
    pipeline.run()