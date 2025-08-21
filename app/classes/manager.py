from config import *
from classes.DAL import DAL
from classes.db_loader import DbLoader
from pandas import DataFrame
from classes.convertor import Convertor 
from classes.processor import Processor
from pymongo.database import Database


class Manager:

    def __init__(self,connection_string ,  iran_db_name) -> None:
        self.set_iran_connection(connection_string ,  iran_db_name)

        self.my_connection = DAL(f"mongodb://{user}:{password}@{host}:27017/{dbname}?authSource=admin" , dbname)
        self.my_db:Database = self.my_connection.get_conn()
        Processor.loadnitk()



# ------------------------------------------------------------------------------
    def start_operition(self , toload = False):
        print(111111111111111111)
        print(self.iran_connection.get_collections())

        data = {collec: DbLoader(self.iran_connection , collec).Select() for collec in self.iran_connection.get_collections()}

        for k,v in data.items():
            if k == "tweets":
                df = Convertor.df_from_list(v)
                df = self.add_coloms(df)
                json = Convertor.list_from_df(df)

                if toload:
                    self.load(k,json)
                return v

# ------------------------------------------------------------------------------
    def set_iran_connection(self,connection_string ,  iran_db_name):
        self.iran_connection:DAL = DAL(connection_string ,iran_db_name)
        self.iran_db:Database = self.iran_connection.get_conn()

# ------------------------------------------------------------------------------
    
    def load(self , name , data):
        s = DbLoader(self.my_connection , name)
        s.insert(data)

# ------------------------------------------------------------------------------

    @staticmethod
    def add_coloms(data:DataFrame):
    

        data = Processor.add_emotion(data)
        data = Processor.add_rare_word(data)
        data = Processor.add_weapon(data)
        # data = Processor.reset_name(data)


        return data
    
    def get_all(self) -> list:
        con = DbLoader(self.my_connection , "tweets")
        
        return con.Select()




      
