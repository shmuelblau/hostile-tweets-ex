from config import *
from classes.DAL import DAL
from classes.db_loader import DbLoader
from pandas import DataFrame
from classes.convertor import Convertor 
from classes.processor import Processor
from pymongo.database import Database
from pymongo.collection import Collection

from classes.logger import get_logger
log = get_logger()

class Manager:
    with open("/app/weapons.txt" , 'r') as f:
            weapons = [w.strip() for w in f.readlines()]
    def __init__(self ) -> None:
        self.set_iran_collection(iran_connection_string ,  iran_db_name , iran_collection_name )

        self.my_connection = DAL(connection_string , dbname)
        self.my_db:Database = self.my_connection.get_conn()
        self.my_collection_name = iran_collection_name
        Processor.loadnitk()


       


# ------------------------------------------------------------------------------
    def start_operition(self , toload = True):
        
        log.info("start operition ")

        data = self.iran_collection.Select()
        log.info(f"get a data from collection len = {len(data)}")

        
        df = Convertor.df_from_list(data)
        df = self.add_coloms(df)
        json = Convertor.list_from_df(df)

        if toload:
            self.load(self.my_collection_name,json)
        

# ------------------------------------------------------------------------------
    def set_iran_collection(self,connection_string ,  iran_db_name , iran_collection_name):
        self.iran_connection:DAL = DAL(connection_string ,iran_db_name)
        self.iran_db:Database = self.iran_connection.get_conn()
        self.iran_collection:DbLoader = DbLoader(self.iran_connection , iran_collection_name)
        self.my_collection_name = iran_collection_name
        log.info(f"set iran collection")

# ------------------------------------------------------------------------------
    
    def load(self , name , data):
        
        s = DbLoader(self.my_connection , name)
        s.insert(data)

# ------------------------------------------------------------------------------

    @staticmethod
    def add_coloms(data:DataFrame):
    

        data = Processor.add_emotion(data)
        data = Processor.add_rare_word(data)
        data = Processor.add_weapon(data , Manager.weapons)
        # data = Processor.reset_name(data)


        return data
    
    def get_all(self) -> list:
        con = DbLoader(self.my_connection , collection)
        
        return con.Select()




      
