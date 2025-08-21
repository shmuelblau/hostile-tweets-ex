from config import *
from DAL import DAL
from db_loader import DbLoader
from pandas import DataFrame
from convertor import Convertor 


class Manager:

    def __init__(self,connection_string ,  iran_db_name) -> None:
        self.set_iran_connection(connection_string ,  iran_db_name)

        self.my_connection = DAL(f"mongodb://{user}:{password}@{host}:27017/{dbname}?authSource=admin" , dbname)
        self.my_db = self.my_connection.get_conn()



# ------------------------------------------------------------------------------
    def start_operition(self):

        data = {collec: DbLoader(self.iran_connection , collec) for collec in self.iran_connection.get_collections()}

        for k,v in data:
            
            df = Convertor.df_from_json(v)
            df = self.add_coloms(df)
            json = Convertor.json_from_df(df)
            self.load(k,json)

# ------------------------------------------------------------------------------
    def set_iran_connection(self,connection_string ,  iran_db_name):
        self.iran_connection = DAL(connection_string ,iran_db_name)
        self.iran_db = self.iran_connection.get_conn()

# ------------------------------------------------------------------------------
    
    def load(self , name , data):
        s = DbLoader(self.my_connection , name)
        s.insert(data)

# ------------------------------------------------------------------------------

    @staticmethod
    def add_coloms(data:DataFrame):
        return data



      
