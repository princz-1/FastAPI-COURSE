from fastapi import FastAPI

app = FastAPI()


# HTTP Method:
#1. GET -> To just show or display any message on the website or the page or on the application. 

@app.get("/")
def home():
    return {"Name":"Prince"}