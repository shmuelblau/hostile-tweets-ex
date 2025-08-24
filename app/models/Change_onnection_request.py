from pydantic import BaseModel

class ChangeConnectionRequest(BaseModel):
    connection_string : str
    db_name : str
    collection_name :str
    

