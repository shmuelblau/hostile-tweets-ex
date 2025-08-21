from fastapi import FastAPI
from fastapi.responses import JSONResponse 

from starlette import status
import uvicorn

from config import *
from classes.manager import Manager
from models.Change_onnection_request import ChangeConnectionRequest




app = FastAPI()

manager = Manager(iran_connection_string ,iran_db_name  )

manager.start_operition()



# =================================================================


@app.get("/")
def home():
    data = manager.get_all()
    return data




@app.post("/change-connection")
def ChangeConnection(request:ChangeConnectionRequest):

    try:
        manager.set_iran_connection(request.connection_string , request.db_name)
        manager.start_operition()
    except:
        return "נכשל"
    
    return "בוצע"

    






if __name__ == "__main__":
    
    uvicorn.run("main:app", host="0.0.0.0", port=5000, reload=True)