# from fastapi import FastAPI
# from pydantic import BaseModel

# app = FastAPI()

# todos = []

# class Todo(BaseModel):  
#     id:int
#     title:str
#     completed:bool

# # Create Data Using The POST Method 
# @app.post("/todos")
# def todo(todo:Todo):
#     todos.append(todo)
#     return {
#         "Message":"Todo Added",
#         "data":todo
#     }


# # Get All Data using GET Method
# @app.get("/todos")
# def get_todos():
#     return todos


# # Get data based on ID using GET Method
# @app.get("/todos/{todo_id}")
# def get_todo(todo_id:int):
#     for todo in todos:
#         if todo.id == todo_id:
#             return todo
#     return {"error":"Error Todo Not Found!!!!"}


# # Updating the data Using PUT method
# @app.put("/todos/{todo_id}")
# def update_todo(todo_id:int,updated_todo:Todo):
#     for index, todo in enumerate(todos):
#         if todo.id == todo_id:
#             todos[index] = updated_todo
#             return{
#                 "Message":"Data Updated",
#                 "data": updated_todo
#             }
#     return {"Error":"Error Found"}


# # Deleting the data using the DELETE Method 
# @app.delete("/todos/{todos_id}")
# def delete_todo(todo_id:int):
#     for index, todo in enumerate(todos):
#         if todo.id == todo_id:
#             todos.pop(index)
#         return {
#             "Message":"Data Deleted"
#         }
#     return {"Error":"Error Found"}



# Create a CRUD Application using FastAPI 

from fastapi import FastAPI ,HTTPException, Path, Query
from pydantic import BaseModel , Field , field_validator
import json


app = FastAPI()

def school():
    with open('School.json', 'r') as file:
        return json.load(file)

def save_school(data):
    with open('School.json', 'w') as file:
        return json.dump(data, file, indent = 4)

@app.get("/student")
def get_student():
    return school()

class SchoolRule(BaseModel):
    id      : str = Field(..., examples = ["01"]) 
    Name    : str = Field(..., min_length = 2, max_length = 20)
    Class   : str = Field(..., pattern=r"^[0-9]{1,2}[a-zA-Z]{0,2}$")
    Subject : str = Field(..., max_length = 10)
    Marks   : int = Field(..., gt = 0, le = 100)


    # We make Custom Rule for Specially Nam 
    @field_validator("Name")
    @classmethod
    def valid_name(cls, value):
        if not value.replace(" ", "").isalpha():
            raise valueError("Name must contain only letters and spaces")

        return value.title()


    # We make Custom Rule for Specially Subject
    @field_validator("Subject", mode="before")
    @classmethod
    def valid_subject(cls, value):
        if isinstance(value, str):
            return value.strip().capitalize()

        return value

@app.post('/create', status_code = 201)
def create_student(student : SchoolRule):
    data = school()

    if student.id in data:
        raise HTTPException(
            status_code = 400,
            detail = f"Student with id '{student.id}' already exist!"
        )
    
    data[student.id] = student.model_dump(exclude = {"id"})
    save_school(data)

    return {
        "Message": "Student Form Submitted",
        "Student Details" : student
    }

class UpdateSchool(BaseModel): 
    Name    : str | None = Field(None, min_length = 2, max_length = 20)
    Class   : str | None = Field(None, pattern=r"^[0-9]{1,2}[a-zA-Z]{0,2}$")
    Subject : str | None = Field(None, max_length = 10)
    Marks   : int | None = Field(None, gt = 0, le = 100)


@app.put('/update/{student_id}')
def update_student(
    student_update : UpdateSchool,
    student_id : str = Path(..., description = "Enter Student Id", examples = ["01"]) 
):
    data = school()

    if student_id not in data:
        raise HTTPException(
            status_code = 404,
            details = f"Student '{student_id}' not Found!"
        )
    
    #STEP1 -> the student as it is right now.
    existing = data[student_id] #data[01]

    #STEP2 -> Only the field the client actually sent
    update = student_update.model_dump()

    #STEP3 -> Copy the new value on the top of old one 
    for key, value in update.items():
        existing[key] = value

    #STEP4 -> Check the final student again
    student = SchoolRule(id=student_id, **existing)

    data[student_id] = student.model_dump(exclude = ["id", "grade"])
    save_school(data)

    return {
        "Message" : "Student Form Updated",
        "Student" : student
    }


@app.delete('/delete/{student_id}')
def delete_student(
    student_id : str = Path(..., description = "Enter Student Id", examples = ["01"] )  
):

    data = school()

    if student_id not in data:
        raise HTTPException(
            ststus_code = 404,
            detail = f"Student '{student_id}' Not Found!"
        ) 
    
    del data[student_id] #data[01]
    save_school(data)

    return {
        "Message" : f"Student '{student_id}' Form Deleted!"
    }