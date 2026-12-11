# Query Parameters

This lesson accepts optional and defaulted values on `/users`, `/products`, and `/items`. Query parameters come after `?` in a URL, for example `/products?limit=5`.

## Key ideas

- Query parameters are commonly used for optional filters, search terms, sorting, and pagination.
- FastAPI treats function parameters that are not part of the path or request body as query parameters.
- A default value makes a query parameter optional.
- Type annotations allow FastAPI to parse and validate query values.

## Interview questions

1. **What is a query parameter?**  
   It is a named value supplied after `?` in a URL. Multiple parameters are separated by `&`, for example `/items?name=book&price=10`.

2. **How does a query parameter differ from a path parameter?**  
   A path parameter is part of the URL path and commonly identifies a resource. A query parameter follows `?` and commonly modifies or filters a request.

3. **How do you make a query parameter optional?**  
   Give it a default value, such as `name: str | None = None` in modern Python.

4. **What does `limit: int = 10` mean?**  
   The `limit` query parameter is optional and defaults to `10`; if provided, FastAPI validates it as an integer.

5. **How can an endpoint accept multiple query parameters?**  
   Declare multiple function parameters with defaults or required values. FastAPI reads each from the query string unless it is otherwise declared.

