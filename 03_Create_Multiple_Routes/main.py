from fastapi import FastAPI
import json

app = FastAPI()

# Home Route
@app.get("/")
def home():
    return {
        "Name": "Prince",
        "Age": 21,
    }

# About Routes
@app.get("/about")
def about():
    return {"This is About Us Page"}

# Users Rotues
@app.get("/users")
def users():
    return {
        "users":["Shubh","Parth","Heramb"]
    }


def get_student():  # we call it helper function
    with open("./student.json","r") as file:
        return json.load(file)

@app.get("/student")
def get_data():
    return get_student()

