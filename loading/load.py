from dotenv import load_dotenv
import os 
                                            #conn is the connection object i derived in main.py and cur is the cursor object, cur = conn.cursor()
def load_transformed_data(transformed_data, conn, cur):
    load_dotenv(r"C:\Users\Aman\ETL Projects\real_time_data_platform\details.env")

    class LoadingError(Exception): # I created this class LoadingError(Exception), obviously it inherits from Exception,                                          
        def __init__(self, detail):             # This is a design feature that allows to track and prevent propogation of errors.
            self.detail = detail
            super().__init__(detail)

    try:                          #  loading the transformed_data while preventing loading duplicate ids
        for x in transformed_data:
            #Uses the cur object cur and cur.execute tells python to execute the sql query in the parenthesis
            cur.execute(       
            """    
            INSERT INTO todos (id, title, completed)
            VALUES (%s, %s, %s)      
            ON CONFLICT(id)
            DO UPDATE SET
            title = EXCLUDED.title,
            completed = EXCLUDED.completed

            WHERE todos.title IS DISTINCT FROM EXCLUDED.title
            OR todos.completed  IS DISTINCT FROM EXCLUDED.completed;
            """, (x["id"],x["title"], x["completed"])) 
            # here, %s is a placeholder for the values supplied in the tuple.

            # The key concept I used here is Idempotent insert, it prevents duplicate records with the same ID.

        conn.commit()

    except LoadingError:
        raise LoadingError(detail = "Loading Error ")



