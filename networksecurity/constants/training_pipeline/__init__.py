import os
import sys
import numpy as np
import pandas as pd

"""
common constants for the training pipeline
"""

TARGET_COLUMN : str = "Result"
PIPELINE_NAME: str = "NetworkSecurity"
ARTIFACT_DIR: str = "Artifacts"
FILE_NAME : str = "PhisingData.csv"
TRAIN_FILE_NAME : str = "train.csv"
TEST_FILE_NAME: str = "test.csv"
SCHEMA_FILE_PATH: str = os.path.join("data_schema", "schema.yaml")
SAVED_MODEL_PATH: str = os.path.join("saved_models")
MODEL_FILE_NAME: str = "model.pkl"

"""
data ingestion constants (names start with DATA_INGESTION VAR NAME)

"""

DATA_INGESTION_COLLECTION_NAME: str = "NetworkData"
DATA_INGESTION_DATABASE_NAME : str = "Narad"
DATA_INGESTION_DIR_NAME :str = "data_ingestion"
DATA_INGESTION_FEATURE_STORE_DIR: str = "feature_store"
DATA_INGESTION_INGESTED_DIR : str = "ingested"
DATA_INGESTION_TRAIN_TEST_SPLIT_RATIO: float = 0.2

"""

data validation related constand start with DATA_VALIDATION VAR NAME
"""

DATA_VALIDATION_DIR_NAME : str = "data_validation"
DATA_VALIDATION_VALID_DIR :str = "validated"
DATA_VALIDATAION_INVALID_DIR : str = "invalid"
DATA_VALIDATION_DRIFT_REPORT_FILE_NAME: str = "drieft_report"
DATA_VALIDATION_REPORT_FILE_NAME : str = "report.yaml"
PREPROCESSING_OBJECT_FILE_NAME : str = "preprocessing.pkl"



"""
data transformation related constant start with DATA_TRANSFORMATION VAR NAME
"""

DATA_TRANSFORMATION_DIR_NAME:str = "data_transformation"
DATA_TRANSFORMATION_TRANSFORMED_DATA_DIR : str = "transformed"
DATA_TRANSFORMATION_TRANSFORMED_OBJECT_DIR: str = "transformed_object"

# kkn imputer to replace nan values
DATA_TRANSFORFORMATION_IMPUTER_PARAMS: dict = {
    "missing_values" : np.nan,
    "n_neighbours" : 3,
    "weights": "uniform"

}
DATA_TRANSFORMATION_TRAIN_FILE_PATH : str = "train.npy"
DATA_TRANSFORMATION_TEST_FILE_PATH : str = "test.npy"


"""
model trainer related constant start with MODEL_TRAINER VAR NAME
"""

MODEL_TRAINER_DIR_NAME: str = "model_tainer"
MODEL_TRAINER_TRAINED_MODEL_DIR:str = "trained_model"
MODEL_TRAINER_TRAINED_MODEL_NAME: str = "model.pkl"
MODEL_TRAINER_EXPECTED_SCORE: float =  0.6
MODEL_TRAINER_OVER_FITTING_UNDER_FITTING_THRESHHOLD:float = 0.05
TRAINING_BUCKET_NAME :str = "networksecurity"