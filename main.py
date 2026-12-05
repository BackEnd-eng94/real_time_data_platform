from extraction import extract
import psycopg
from transformation import transform
from dotenv import load_dotenv
import os
from loading import load 
from psycopg.rows import dict_row
from loading import load

load_dotenv(r"C:\Users\Aman\ETL Projects\real_time_data_platform\details.env")

class MissingDataBaseConfig(Exception):
    def _init__ (self, detail):
        self.detail = detail
        super().__init__(detail)

def get_connection():

    if os.getenv("DB_PASSWORD") is None or os.getenv("DB_PASSWORD") =="" or os.getenv("DB_USER") is None or os.getenv("DB_USER") == "" or os.getenv("DB_NAME") is None or os.getenv("DB_NAME")== "" or os.getenv("DB_PORT") is None or os.getenv("DB_PORT") == "" or os.getenv("DB_HOST") is None or os.getenv("DB_HOST") == "":
        raise MissingDataBaseConfig(detail = "Unauthorized")
            
    
    conn = psycopg.connect(dbname= os.getenv("DB_NAME"), 
                           user = os.getenv("DB_USER"), 
                           password= os.getenv("DB_PASSWORD"), 
                           port= os.getenv("DB_PORT"),
                           host= os.getenv("DB_HOST") )

    cur = conn.cursor()

    cur.execute

    return conn, cur

def main():
    data = extract.extract_todos()
    transformed_data = transform.transform_todos(data)
    conn, cur = get_connection()

    load.load_transformed_data(transformed_data, conn,cur)

    records_extracted = len(data)
    records_transformed = len(transformed_data)
    records_loaded = len(transformed_data)

    return records_extracted, records_transformed, records_loaded
    

if __name__ == "__main__":
    main()

