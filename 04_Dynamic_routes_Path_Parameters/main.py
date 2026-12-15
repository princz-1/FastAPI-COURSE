from fastapi import FastAPI , HTTPException, Path
import json
app = FastAPI()

# @app.get("/")
# def home():
#     return {
#         "name":"Prince",
#         "Age":21
#     }


# Dynamic Routes using the Path Parameter 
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
        "User_Id": user_id
    }



def stud():
    with open('student.json','r') as file: 
        return json.load(file)
    
@app.get('/stud')
def get_stud():
    return stud()

#Path Parameter => It is a variable value embedded in a URL path and used to identify or select a resource.

# Student_id -> This is our Path Parameter. 
@app.get('/stud/{student_id}')
def get_id(
    student_id : str = Path(...,
    description="This is student Id",
    examples=["S001"])
    ):
    data = stud()

    if student_id not in data:
        raise HTTPException(
            status_code = 404,
            detail = f"Student With Id {student_id} Does't exist."
        )
    return data[student_id]


