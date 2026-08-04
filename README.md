# Week 2 Python Backend

A minimal FastAPI application demonstrating the fundamentals of REST APIs, validation using Pydantic, and automatic Swagger documentation.

## Items API

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | /health | Health Check |
| GET | /items | Retrieve all items |
| GET | /items/{id} | Retrieve item |
| POST | /items | Create item |
| PUT | /items/{id} | Update item |
| DELETE | /items/{id} | Delete item |

### Swagger Documentation

The interactive API documentation (Swagger UI) is automatically generated and available at:

```
http://127.0.0.1:8000/docs
```

### Swagger UI CRUD Example Walkthrough

To test the full lifecycle of an item using the Swagger UI:

1. **Create an Item (POST /items)**:
   - Expand the `POST /items` endpoint and click **Try it out**.
   - In the request body, enter `{"name": "Mechanical Keyboard"}` and click **Execute**.
   - Verify the response code is `201` and returns `{"id": 1, "name": "Mechanical Keyboard"}`.

2. **Read Items (GET /items and GET /items/{id})**:
   - Expand `GET /items` and click **Execute** to see all items. It should return `[{"id": 1, "name": "Mechanical Keyboard"}]`.
   - Expand `GET /items/{id}`. Enter `1` for the `id` parameter and click **Execute**. Verify it returns the created keyboard.

3. **Update the Item (PUT /items/{id})**:
   - Expand `PUT /items/{id}` and click **Try it out**.
   - Enter `1` for `id` and change the request body `name` to `"Wireless Keyboard"`.
   - Click **Execute** and check that it returns `{"id": 1, "name": "Wireless Keyboard"}` with a `200` status.

4. **Delete the Item (DELETE /items/{id})**:
   - Expand `DELETE /items/{id}`.
   - Enter `1` for `id` and click **Execute**.
   - Verify the response status code is `204` (No Content).
   - If you query `GET /items/1` or `GET /items` now, the item will no longer exist (404 and empty list respectively).

## PostgreSQL Setup

### Create Database

```sql
CREATE DATABASE week2_python;
```

### Execute Schema

Execute the schema creation file:

```sql
database/schema.sql
```

### Configure Environment

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Fill in the database credentials inside `.env`:

```
DB_HOST=localhost
DB_PORT=5432
DB_NAME=week2_python
DB_USER=postgres
DB_PASSWORD=YourPasswordHere
```

### Install

```bash
pip install -r requirements.txt
```

### Run

```bash
uvicorn app:app --reload
```

### Swagger

```
http://localhost:8000/docs
```

## Learning Outcomes

Throughout this workspace, the following core backend concepts were explored and applied:

- **FastAPI Fundamentals**: Bootstrapping ASGI-compliant applications, path operations, handling request parameters, and utilizing Uvicorn server loops.
- **CRUD APIs**: Designing clean HTTP verb architectures for Resource State transitions (Create, Read, Update, Delete).
- **Pydantic Validation**: Declaring input body expectations, data boundaries (character limits), and automatic request payload schema testing.
- **Response Models**: Separating raw database representations from outbound responses by sanitizing output structures.
- **HTTPException**: Throwing precise status code errors with meaningful context details.
- **Automatic Swagger**: Seamless zero-config interactive endpoint discovery using metadata specs.
- **Mock Data**: Structuring stateful in-memory stores to accelerate endpoint iteration and test integration patterns.

### Documentation Files

- [FastAPI Key Concepts](file:///d:/01. Projects/AI Workspace/Week-2-Python/docs/fastapi-notes.md)
- [Express (Node.js) vs. FastAPI (Python) Comparison](file:///d:/01. Projects/AI Workspace/Week-2-Python/docs/node-vs-fastapi.md)
- [Week 2 Project Summary](file:///d:/01. Projects/AI Workspace/Week-2-Python/docs/week-2-summary.md)
