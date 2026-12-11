# Request Bodies

This lesson uses a POST endpoint that accepts a user payload. Its current example types the payload as a plain `dict`; the next lessons introduce Pydantic models for a more explicit schema and automatic validation.

## Key ideas

- A **request body** carries data in the HTTP request, commonly as JSON.
- POST requests are often used to submit data or create a resource.
- FastAPI can parse a JSON body into Python data.
- A bare dictionary does not describe the expected fields as clearly as a Pydantic model.

## Interview questions

1. **What is an HTTP request body?**  
   It is data sent with a request, typically used to submit a structured payload such as JSON.

2. **When is a request body preferable to query parameters?**  
   Use a body for structured or larger input data, especially when creating or updating a resource. Query parameters are better suited to small options such as filters.

3. **Why is POST commonly used with a request body?**  
   POST is commonly used to submit data for processing or to create a resource, with the input sent in the body.

4. **What are the limitations of accepting a plain `dict`?**  
   The expected fields and their types are not explicitly defined, making validation and API documentation less precise than with a schema model.

5. **How does a Pydantic model improve request-body handling?**  
   It defines the expected fields and types, lets FastAPI validate incoming JSON, and contributes a clear schema to generated API documentation.

