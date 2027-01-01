import psycopg
from dotenv import load_dotenv
import os
from psycopg.rows import dict_row

load_dotenv(r"C:\Users\Aman\real-time-data-platform\real_time_data_platform\details.env")

class MissingDataBaseConfig(Exception):  # Important to segregate login issues if any

    def __init__ (self, detail):
        self.detail = detail
        super().__init__(detail)


def get_connection():
            
    if os.getenv("DB_PASSWORD") is None or os.getenv("DB_PASSWORD") =="" or os.getenv("DB_USER") is None or os.getenv("DB_USER") == "" or os.getenv("DB_NAME") is None or os.getenv("DB_NAME")== "" or os.getenv("DB_PORT") is None or os.getenv("DB_PORT") == "" or os.getenv("DB_HOST") is None or os.getenv("DB_HOST") == "":
        raise MissingDataBaseConfig(detail = "Unauthorized")    # Raise exception if fields dont match
            

    
    conn = psycopg.connect(dbname= os.getenv("DB_NAME"), 
                           user = os.getenv("DB_USER"), 
                           password= os.getenv("DB_PASSWORD"), 
                           port= os.getenv("DB_PORT"),          #row_factory for converting each row into a dictionary.
                           host= os.getenv("DB_HOST"), row_factory = dict_row )

    return conn


conn = get_connection()

print(type(conn))


