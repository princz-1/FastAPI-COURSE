# Introduction to Pydantic

This lesson defines a `User` model with `name` and `age` fields using `pydantic.BaseModel`. The POST route accepts `User` rather than an unstructured dictionary.

## Key ideas

- Pydantic models describe the shape and types of data using Python classes.
- FastAPI uses a model parameter to parse and validate a JSON request body.
- Invalid input produces a structured validation response rather than silently becoming valid data.
- Model schemas also help FastAPI generate API documentation.

## Interview questions

1. **What is Pydantic?**  
   Pydantic is a Python library for defining data schemas and validating data against them.

2. **What does inheriting from `BaseModel` provide?**  
   It makes the class a Pydantic model, with model parsing, validation, and schema-related behavior.

3. **How does FastAPI use a Pydantic model in a route?**  
   When a model is declared as a route parameter, FastAPI reads the request body, validates it against the model, and passes the resulting model instance to the function.

4. **What happens when a required model field is missing?**  
   The input fails validation, and FastAPI returns a client error response that identifies the invalid request data.

5. **Why use a model instead of accepting any dictionary?**  
   A model clearly defines allowed fields and types, provides automatic validation, and improves the generated API schema.

