# Dynamic Routes and Path Parameters

This lesson defines `/users/{user_id}`. The value in the URL is captured as `user_id` and passed to the route function. The current example annotates it as `str`.

## Key ideas

- A **path parameter** is part of the URL path, such as the `user_id` in `/users/42`.
- Put the parameter name in braces in the route path and use a matching function parameter.
- Python type annotations let FastAPI parse and validate path values. For example, `user_id: int` requires an integer.
- A route handler should return the value itself, not wrap a plain string in braces (which creates a Python set).

## Interview questions

1. **What is a path parameter?**  
   It is a variable value embedded in a URL path and used to identify or select a resource.

2. **How do you declare a path parameter in FastAPI?**  
   Include it in braces in the route, such as `@app.get("/users/{user_id}")`, and declare a matching function argument.

3. **What does annotating a path parameter as `int` do?**  
   FastAPI parses the URL value as an integer and returns a validation error if it cannot be converted.

4. **When should a value be a path parameter rather than a query parameter?**  
   Use a path parameter when the value identifies a resource or is essential to the resource path; use query parameters for optional filtering, sorting, or pagination.

5. **Why is `{"User_Id": {user_id}}` incorrect for returning a string?**  
   The inner braces create a Python set. Use `{"User_Id": user_id}` to return the string as the value in the response object.

