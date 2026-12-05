from dotenv import load_dotenv
import os 

def load_transformed_data(transformed_data, conn, cur):
    load_dotenv(r"C:\Users\Aman\ETL Projects\real_time_data_platform\details.env")

    class LoadingError(Exception):
        def __init__(self, detail):
            self.detail = detail
            super().__init__(detail)


    # conn = psycopg.connect(dbname= os.getenv("DB_NAME"), user= os.getenv("DB_USER"), password = os.getenv("PASSWORD"), port = os.getenv("DB_PORT"), host = os.getenv("DB_HOST"))

    try:
        for x in transformed_data:

            cur.execute(
            """   
            INSERT INTO todos (id, title, completed)
            VALUES (%s, %s, %s) """
                        
                        , (x["id"],x["title"], x["completed"]))


        conn.commit()

    except LoadingError:
        raise LoadingError(detail = "Loading Error ")



