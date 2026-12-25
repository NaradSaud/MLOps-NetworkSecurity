
import sys

from networksecurity.components.data_ingestion import DataIngestion
from networksecurity.entity.config_entity import (
    DataIngestionConfig,
    TrainingPipelineConfig
)
from networksecurity.exception.exception import NetworkSecurityException
from networksecurity.logging.logger import logging


if __name__ == "__main__":
    try:
        # Step 1: Create the main pipeline configuration
        training_pipeline_config = TrainingPipelineConfig()

        # Step 2: Pass the pipeline configuration
        # to the data ingestion configuration
        data_ingestion_config = DataIngestionConfig(
            training_pipeline_config=training_pipeline_config
        )

        # Step 3: Create DataIngestion object
        data_ingestion = DataIngestion(data_ingestion_config)

        logging.info("Initiating data ingestion")

        # Step 4: Execute data ingestion
        data_ingestion_artifact = data_ingestion.initiate_data_ingestion()

        print(data_ingestion_artifact)

    except Exception as e:
        raise NetworkSecurityException(e, sys)
print("Data ingestion object:", data_ingestion)
print("Data ingestion artifact:", data_ingestion_artifact)
print("Artifact type:", type(data_ingestion_artifact))