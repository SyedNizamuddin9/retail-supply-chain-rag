

import duckdb
import pandas as pd
import os


class StructuredDataSource:
    """
    This machine loads our raw data into SQLite in memory database & and
    exposes a SQL execution interface
    """

    #attributes are csv data path,
    #creating a duck db in memory for dev & python conn to it
    #later changed to persistent memory on disk
    #loading tabular data into SQL DB automatically when class obj instantiated and expose a SQL execution interface
    def __init__(self,csv_path: str,db_path: str  = "store_data.duck_db"):
        self.csv_path = csv_path
        self.db_path = db_path
        self.conn = duckdb.connect(database= self.db_path)
        self._load_csv_as_table()#autoamtic execution/internal method

    def _load_csv_as_table(self):
        """
        Internal method:
        Loads CSV into duckdb as a RDMS table called store_data 
        """
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS store_data AS
            SELECT * FROM read_csv_auto(?)
        """, [self.csv_path])


    def run_query(self,query:str) ->pd.DataFrame:
        """
        Exectute query (SQL query) which is obtained from LLM, and 
        return result as pandas dataframe

        """
        return self.conn.execute(query=query).fetch_df()

    

