# Pydantic Models and Nested Data

This lesson defines request schemas for users, including an `Address` model nested inside a user model. Nested models represent structured JSON objects inside other JSON objects.

## Key ideas

- Each model describes a reusable data structure with typed fields.
- A field typed as another Pydantic model must itself be an object matching that model's schema.
- Pydantic validates nested fields as well as top-level fields.
- Clear, uniquely named models make schemas easier to read and reuse.

## Interview questions

1. **What is a Pydantic model?**  
   It is a Python class, usually derived from `BaseModel`, that defines a data structure and validates input against its field types.

2. **What is a nested model?**  
   It is a Pydantic model used as a field type inside another model, such as an `Address` field inside a `User`.

3. **How does FastAPI validate nested request data?**  
   It parses the JSON body and validates each nested object against the corresponding Pydantic model, reporting validation errors for invalid fields.

4. **Why use nested models instead of a flat dictionary?**  
   Nested models give related data a clear structure, explicit types, automatic validation, and a more accurate API schema.

5. **What should you consider when designing model fields?**  
   Choose meaningful names and appropriate types, and decide explicitly which fields are required, optional, or have defaults.

