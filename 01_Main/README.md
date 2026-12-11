# FastAPI Basics

This lesson introduces a minimal FastAPI application. In `main.py`, `app = FastAPI()` creates the application, and the `@app.get("/")` route handles HTTP GET requests to the root URL.

## Key ideas

- An **API** (Application Programming Interface) is a defined way for software systems to communicate.
- A **web API** commonly accepts HTTP requests and returns data, often as JSON.
- **FastAPI** is a Python framework for building APIs. It uses Python type hints for validation and generates interactive API documentation.
- A **route** (or path operation) connects an HTTP method and URL path to a Python function.

## Interview questions

1. **What is an API?**  
   An API is an interface that lets one software component request data or actions from another using agreed-upon rules.

2. **What is FastAPI?**  
   FastAPI is a Python framework for building web APIs. It supports type-driven request validation, asynchronous endpoints, and generated OpenAPI documentation.

3. **What is the difference between an API and a web API?**  
   An API is a general software interface. A web API is an API exposed over web protocols such as HTTP.

4. **What does `app = FastAPI()` do?**  
   It creates the FastAPI application instance where routes, settings, and other application behavior are registered.

5. **What does `@app.get("/")` mean?**  
   It registers the decorated function as the handler for GET requests to the root path `/`.

