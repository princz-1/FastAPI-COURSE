from fastapi import FastAPI # here we import the  FastAPI 

app = FastAPI() # Here, FastAPI is a class provided by the FastAPI library. By using FastAPI(), we create an object (instance) of that class and store it in the variable app.

# Through this object, we can access its methods and attributes, such as app.get(), app.post(), and app.put(), to create API endpoints.


@app.get("/") # That is the decorater with the endpoint 
def home(): # Here is the Normal Function It's Show in the above URL 
    return {"Name": "Prince"}
