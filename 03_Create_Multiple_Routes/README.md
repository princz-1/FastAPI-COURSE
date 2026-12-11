# Creating Multiple Routes

This lesson defines several endpoints in one FastAPI application: `/`, `/about`, and `/users`. Each route is connected to its own Python function.

## Key ideas

- A route combines an HTTP method, such as GET, with a URL path.
- Multiple routes can be registered on the same FastAPI application.
- A route handler's returned Python data is converted to a JSON response by FastAPI.
- Choose paths and HTTP methods that make each endpoint's purpose clear.

## Interview questions

1. **What is a route in FastAPI?**  
   A route maps an HTTP method and URL path to the Python function that handles a matching request.

2. **Can one FastAPI application have multiple routes?**  
   Yes. Each route can use a different path, method, or handler function, as in this lesson's root, about, and users endpoints.

3. **What does `@app.get("/users")` register?**  
   It registers the function below it to handle GET requests sent to `/users`.

4. **How does FastAPI return a dictionary from a route?**  
   FastAPI serializes the dictionary as a JSON response by default.

5. **When should an API use a method other than GET?**  
   Use methods according to the operation: POST commonly creates or submits data, PUT replaces or updates a resource, and DELETE removes one. GET is intended to retrieve data.

