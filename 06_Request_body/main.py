from fastapi import FastAPI 

app = FastAPI()

# Request Body using Post Method And getting data from user, It's written in URL 
# @app.post("/create-user")
# def create_user(name:str,age:int):
#     return  {
#     "Name":name,
#     "Age": age
# }



# Request Body using Post Method with dict And getting data from user, It's written in swaggerUI 
@app.post("/create-user")
def create_user(user:dict): # here we go with the dict it's not recommended bcoz it's unstructured and manually validate  
    return  {
    "message":"User Created",  #http://127.0.0.1:8000/create-user
    "data":user
}
