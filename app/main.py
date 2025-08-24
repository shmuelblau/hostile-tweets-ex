from fastapi import FastAPI
from fastapi.responses import JSONResponse 

from starlette import status
import uvicorn

from config import *
from classes.manager import Manager
from models.Change_onnection_request import ChangeConnectionRequest



from classes.logger import get_logger



app = FastAPI()

log =  get_logger()

manager = Manager( )

log.info(f"iran_connection_string = {iran_connection_string}")
log.info(f"iran_db_name = {iran_db_name}")
log.info(f"iran_collection_name = {iran_collection_name}")

log.info(f"user ={user}")
log.info(f"password ={password}")
log.info(f"dbname ={dbname}")
log.info(f"collection ={collection}")
log.info(f"host ={host}")

manager.start_operition()

# =================================================================


@app.get("/")
def home():

    data = manager.get_all()
    log.info(F"return a data len {len(data)}")
    
    return list(data)




@app.post("/change-connection")
def ChangeConnection(request:ChangeConnectionRequest):

    try:
        manager.set_iran_collection(request.connection_string , request.db_name , request.collection_name )
        manager.start_operition()
        log.info("set a new connection")
    except Exception as e:
        log.info(f"error: {e}")
        return "נכשל"
    
    return "בוצע"

    






if __name__ == "__main__":
    
    uvicorn.run("main:app", host="0.0.0.0", port=5000, reload=True)