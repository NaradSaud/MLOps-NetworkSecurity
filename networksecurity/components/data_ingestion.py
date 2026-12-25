import os 
import sys
from typing import List


import certifi
import numpy as np
import pandas as pd
import pymongo 
from dotenv import load_dotenv
from sklearn.model_selection import train_test_split


from networksecurity.entity.artifact_entity import DataIngestionArtifact
from networksecurity.entity.config_entity import DataIngestionConfig
from networksecurity.exception.exception import NetworkSecurityException
from networksecurity.logging.logger import logging


load_dotenv()
MONGO_DB_URL = os.getenv("mongodb_url")
# print(MONGO_DB_URL)



class DataIngestion:
    def __init__(self, data_ingestion_config: DataIngestionConfig):
        try:
            self.data_ingestion_config = data_ingestion_config
        except Exception as e:
            raise NetworkSecurityException(e,sys)

    def export_collection_as_dataframe(self)-> pd.DataFrame:
        """step1:
        read the whole mongodb collection into a dataframe
        """
        try:
            database_name = self.data_ingestion_config.database_name
            collection_name = self.data_ingestion_config.collection_name
            self.mongo_client = pymongo.MongoClient(MONGO_DB_URL, tlsCAFile = certifi.where())
            collection = self.mongo_client[database_name][collection_name]


            df = pd.DataFrame(list(collection.find()))

            if "_id" in df.columns.to_list():
                df = df.drop(columns = ["_id"])
                df = df.replace({"na": np.nan})
                return df
        except Exception as e:
            raise NetworkSecurityException(e, sys)

        
    def export_data_into_feature_store(self, dataframe:pd.DataFrame):
        """step 2 keep a raw of this run's data """
        try :
            feature_store_file_path = self.data_ingestion_config.feature_store_file_path
            dir_path = os.path.dirname(feature_store_file_path)
            os.makedirs(dir_path, exist_ok = True)
            dataframe.to_csv(feature_store_file_path, index=False, header=True)
            return dataframe
        except Exception as e:
            raise NetworkSecurityException(e, sys)

        """step3 spllit 80/20 and save the both file"""
    def split_data_as_train_test(self, dataframe: pd.DataFrame):
        try:
            train_set, test_set = train_test_split(dataframe, test_size=self.data_ingestion_config.train_test_split_ratio, random_state=42)
            logging.info("performed train test split on the dataframe")
            logging.info("exited split_data_as_train_test method of Data_Ingestion class")
            dir_path = os.path.dirname(self.data_ingestion_config.training_file_path)
            os.makedirs(dir_path, exist_ok= True)
            logging.info(f"exporting train and test file path.")
            train_set.to_csv(
                self.data_ingestion_config.training_file_path, index= False, header = True
            )
            test_set.to_csv(
                self.data_ingestion_config.testing_file_path, index = False, header = True
            )
            logging.info(f"exported train and test file path")
        except Exception as e:
            raise NetworkSecurityException (e, sys)

    def initiate_data_ingestion(self):
        try:
            dataframe = self.export_collection_as_dataframe()
            dataframe = self.export_data_into_feature_store(dataframe)
            self.split_data_as_train_test(dataframe)
            dataingestionartifact = DataIngestionArtifact(trained_file_path=self.data_ingestion_config.training_file_path,
                                                          test_file_path=self.data_ingestion_config.testing_file_path)
            return dataingestionartifact
        except Exception as e:
            raise NetworkSecurityException(e, sys)
