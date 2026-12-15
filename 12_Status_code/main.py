from fastapi import FastAPI, status, HTTPException

app = FastAPI()

# Here how we can Generate Status code  
@app.post("/create-user", status_code = status.HTTP_201_CREATED)
def create_user():
    return {
        "message":"User Created"
    }

# Custom response 
@app.get("/user")
def get_users():
    return{
        "Status":"success",
        "Message": "Fetch",
        "Data": {
            "Name":"Prince",
            "age":24
        }
    }


@app.get("/users/{user_id}")
def get_user():
    if user_id != 1:
        status_codes