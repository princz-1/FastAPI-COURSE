from fastapi import FastAPI

app = FastAPI()

# @app.get("/")
# def home():
#     return {
#         "name":"Prince",
#         "Age":21
#     }


#Dynamic Routes using the Path Parameter 
# @app.get("/users/{user_id}")
# def get_user(user_id):
#     return {
#         "User_Id": {user_id}
#     }



#Dynamic Routes with data types using int
# @app.get("/users/{user_id}")
# def get_user(user_id:int):
#     return {
#         "User_Id": {user_id}
#     }


#Dynamic Routes with data types using str
@app.get("/users/{user_id}")
def get_user(user_id:str):
    return {
        "User_Id": {user_id}
    }

    