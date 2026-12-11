from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

todos = []

class Todo(BaseModel):  
    id:int
    title:str
    completed:bool

# Create Data Using The POST Method 
@app.post("/todos")
def todo(todo:Todo):
    todos.append(todo)
    return {
        "Message":"Todo Added",
        "data":todo
    }


# Get All Data using GET Method
@app.get("/todos")
def get_todos():
    return todos


# Get data based on ID using GET Method
@app.get("/todos/{todo_id}")
def get_todo(todo_id:int):
    for todo in todos:
        if todo.id == todo_id:
            return todo
    return {"error":"Error Todo Not Found!!!!"}


# Updating the data Using PUT method
@app.put("/todos/{todo_id}")
def update_todo(todo_id:int,updated_todo:Todo):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos[index] = updated_todo
            return{
                "Message":"Data Updated",
                "data": updated_todo
            }
    return {"Error":"Error Found"}


# Deleting the data using the DELETE Method 
@app.delete("/todos/{todos_id}")
def delete_todo(todo_id:int):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos.pop(index)
        return {
            "Message":"Data Deleted"
        }
    return {"Error":"Error Found"}

