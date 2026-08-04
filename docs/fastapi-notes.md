# FastAPI Key Concepts

This document summarizes the core FastAPI concepts learned and implemented in the Week 2 Python backend project.

## What is FastAPI

FastAPI is a modern, fast (high-performance), web framework for building APIs with Python 3.8+ based on standard Python type hints.

## ASGI

Asynchronous Server Gateway Interface (ASGI) is the spiritual successor to WSGI. It provides a standard interface between async-capable Python web servers, frameworks, and applications, allowing for asynchronous request processing (handling WebSockets, HTTP2, and long-polling).

## Uvicorn

Uvicorn is a lightning-fast ASGI server implementation, built on top of `uvloop` and `httptools`. It serves as the web server runner for FastAPI applications:

```bash
uvicorn app:app --host 127.0.0.1 --port 8000 --reload
```

## Path Operations

Path Operations define HTTP request endpoints (path + method) and associate them with a handling function:

```python
@app.get("/health")
def health_check():
    return {"status": "ok"}
```

## Request Body

FastAPI uses Pydantic models to declare the schema for request bodies. FastAPI parses the JSON payload automatically:

```python
@app.post("/items")
def create_item(item_in: ItemCreate):
    ...
```

## Path Parameters

Variables declared within the URL path. FastAPI parses these parameters and performs type coercion and validation:

```python
@app.get("/items/{id}")
def get_item(id: int):
    ...
```

## Query Parameters

Function arguments not part of the path are parsed as query parameters (e.g., `?skip=0&limit=10`). They can be optional or have default values.

## Pydantic Models

Data validation and parsing library. Pydantic models define the expected structure, field types, and constraints of data:

```python
class ItemCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
```

## Response Models

Using the `response_model` argument in the path decorator defines the output schema, filters out extra fields, and generates accurate Swagger schema definitions:

```python
@app.get("/items", response_model=List[Item])
```

## Validation

FastAPI automatically validates inputs (path parameters, query parameters, headers, and request bodies) using Pydantic, raising a `422 Unprocessable Entity` response with detailed error descriptions if validation fails.

## HTTPException

A standard exception that can be raised to return HTTP error responses directly to the client:

```python
raise HTTPException(status_code=404, detail="Item not found")
```

## Status Codes

FastAPI supports standard HTTP status codes (e.g., `200 OK`, `201 Created`, `204 No Content`, `404 Not Found`, `422 Unprocessable Entity`) which can be specified directly on decorators or returned dynamically.

## Automatic OpenAPI & Swagger UI

FastAPI parses route definitions, Pydantic schemas, and path parameters to automatically generate an OpenAPI compliant JSON schema. Swagger UI mounts this schema at `/docs` to provide an interactive API playground.

## Mock Data

Using in-memory variables (`items = []`) allows testing API design and endpoints without a database.
