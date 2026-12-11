from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()


# Data validation 
class User(BaseModel):
    name:str
    age:int
    email:str

@app.post("/new_user")
def create_user(user:User):
    return {
        "Message": "User Created",
        "data":user
    }


# Nested Models it is the most using in real world 

class Address(BaseModel):
    city:str
    pincode:int

class User(BaseModel):
    name:str
    age:int
    address:Address

@app.post("/new1_user")
def new1_user(user:User):
    return{
        "Message":"User Created",
        "Data":user
    }