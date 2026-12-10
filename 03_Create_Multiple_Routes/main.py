from fastapi import FastAPI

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
