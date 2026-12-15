from fastapi import FastAPI 
from pydantic import BaseModel

app = FastAPI()

# {
#     "Name":"Prince",
#     "age": 21,
#     "Password": 1234
# }
 
# Response Model => In this model we hide sensitive data like password,tokens,keys etc.  from the outside world and sending the data to frontend UI, Its using real world applications    

class User(BaseModel):
    name:str
    age:int
    password:str

class UserResponse(BaseModel):
    name:str
    age:int

@app.get("/user",response_model=UserResponse)
def get_user():
    return{
        "name":"Prince",
        "age":21,
        "password":"prince123"
    }

