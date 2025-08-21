from fastapi import FastAPI
from fastapi.responses import JSONResponse 

from starlette import status
import uvicorn

from config import *





app = FastAPI()




# =================================================================


@app.get("/")
def home():

    
    
    
    return









if __name__ == "__main__":
    
    uvicorn.run("main:app", host="0.0.0.0", port=5000, reload=True)