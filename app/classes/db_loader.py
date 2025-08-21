import pymongo
from classes.DAL import DAL
from pymongo.database import Database ,Collection


class DbLoader:
    
    def __init__(self,db_connection:DAL  , collection_name):
        
        connection:Database = db_connection.get_conn()
        
        self.collection:Collection = connection[collection_name]
        
        

   
# ---------------------------------------------------------------------------------------

    def Select(self) -> list :

        
        
        return list(self.collection.find())
# ---------------------------------------------------------------------------------------
    def insert(self , data:list[dict]) -> None:

        data=[d.pop("_id") for d in data]

        self.collection.insert_many(data)
        

               

    