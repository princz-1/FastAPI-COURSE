from fastapi import FastAPI
from pydantic  import BaseModel 

app = FastAPI()

class User(BaseModel):
    name:str
    age:int


# Pydantic is used to validate the data from given by the user and it's very structured formate to given the output and also it's handle the error that's the main thing for using pydantic 

@app.post("/create-user")
def create_user(user:User): # Here instead of using dict go ahead with the Pydantic validation 
    return  {
    "message":"User Created",  #http://127.0.0.1:8000/create-user
    "data":user
}
