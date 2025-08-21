import os 

host = os.getenv("HOST" , "localhost")
user = os.getenv("USER" , "shmuel")
password = os.getenv("PASSWORD" , "1234")
dbname = os.getenv("DATABASE" , "iran")


iran_db_name = os.getenv("IRAN_DB_NAME" ,"IranMalDB")
iran_connection_string = os.getenv("IRAN_CONNECTION_STRING" ,"mongodb+srv://IRGC:iraniraniran@iranmaldb.gurutam.mongodb.net/")

