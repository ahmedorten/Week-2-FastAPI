# Week 2 Project Summary

This document summarizes the development and completion of the Week 2 FastAPI project.

## Objective

The objective was to bootstrap a minimal python web backend using FastAPI, implementing a complete CRUD API for an "Items" resource using in-memory mock data, input schema validation, path parameter constraints, and automated interactive API documentation (Swagger UI).

## Technologies Used

- **Python**: Core programming language.
- **FastAPI**: Modern, high-performance web framework.
- **Uvicorn**: ASGI server to run the application.
- **Pydantic**: Data validation and parsing using Python type hints.

## Features Implemented

- **Health Endpoint**: `GET /health` to monitor server uptime.
- **GET Items**: Retrieve all items.
- **GET Item By Id**: Retrieve a specific item.
- **POST Item**: Create a new item (201 Created).
- **PUT Item**: Update an existing item (200 OK).
- **DELETE Item**: Remove an item (204 No Content).
- **Validation**: Pydantic models validate character boundaries (1-100 characters) and required fields.
- **Response Models**: Schema validation and filtering on the outbound response.
- **Path Validation**: Limit `id` parameters to integers strictly greater than 0 (`gt=0`).
- **Swagger UI**: Interactive OpenAPI documentation automatically mounted at `/docs`.

## Verification

The following scenarios were verified successfully using an automated request verification script:

1. **GET /items** starts empty (`[]` with status 200).
2. **POST /items** successfully creates a new item with auto-incremented ID (`{"id": 1, "name": "Keyboard"}`).
3. **GET /items/1** retrieves the newly created item successfully.
4. **PUT /items/1** updates the item and returns the updated representation.
5. **DELETE /items/1** removes the item (returns status 204).
6. **GET /items/1** after deletion returns a 404.
7. **PUT /items/999** (non-existent item) returns a 404.
8. **DELETE /items/999** (non-existent item) returns a 404.
9. **POST /items** with empty/missing fields returns a 422 validation error.
10. **GET /items/-1** (violating `id > 0` path validation constraint) returns a 422 validation error.

## Lessons Learned

- **Type Hint Integration**: Using Python type hints combined with Pydantic schemas makes data validation, documentation, and parsing extremely straightforward without custom code blocks.
- **ASGI Advantages**: Uvicorn combined with FastAPI provides a robust, fast async server environment.
- **Developer Speed**: Automatic Swagger UI reduces verification iteration cycles, eliminating the need to compile separate postman collections or API reference pages manually.
