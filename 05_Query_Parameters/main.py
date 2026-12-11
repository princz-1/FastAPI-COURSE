from fastapi import FastAPI

app = FastAPI()

# Query Parameter with the using this URL (users/name=prince)
# @app.get("/users")
# def get_users(name):
#     return{
#         "Name":name
#     }

# Query Parameter with the using this URL (users/name=prince) but this way we are getting error if we don't assign any value so in this way to using (name:str = None)  
@app.get("/users")
def get_users(name:str = None):
    return{
        "Name":name
    }



# Query Parameter with the using Default parameters  
@app.get("/products")
def get_products(limit:int = 10):
    return{
        "Limit":limit
    }


# Query Parameter with the using Multiple parameters  
@app.get("/items")
def get_items(name:str = None,price:int = 10):
    return{
        "ItemsName":name,
        "Price": price
    }



