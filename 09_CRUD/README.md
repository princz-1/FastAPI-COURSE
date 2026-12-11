# CRUD Operations

This lesson demonstrates create, read, update, and delete operations for todo items using FastAPI routes and a Pydantic `Todo` model. The `todos` list stores data in memory for this example.

## Key ideas

- **CRUD** means Create, Read, Update, and Delete.
- HTTP methods commonly map to CRUD actions: POST, GET, PUT, and DELETE.
- Path parameters can identify an item, such as `/todos/{todo_id}`.
- The in-memory list is temporary: data is lost when the process restarts and is not shared reliably between multiple workers. Real applications typically use a database.
- Production APIs should use appropriate HTTP status codes, including `404 Not Found` when a requested item does not exist.

## Interview questions

1. **What does CRUD stand for?**  
   Create, Read, Update, and Delete, the basic operations for managing stored records.

2. **Which HTTP methods commonly correspond to CRUD operations?**  
   POST commonly creates, GET reads, PUT replaces or updates, and DELETE removes a resource.

3. **Why does the todo endpoint use a Pydantic model?**  
   The model defines the expected fields and types and lets FastAPI validate incoming todo data.

4. **What is a limitation of storing todos in a Python list?**  
   The data is in memory, so it disappears on restart and may not be consistent across multiple application workers. It is suitable for a learning example, not durable production storage.

5. **What should an API return when a requested todo ID does not exist?**  
   It should return an HTTP `404 Not Found` response, commonly raised with FastAPI's `HTTPException`, rather than returning an error-shaped JSON object with a success status.

