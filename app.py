from typing import List, Optional
from fastapi import FastAPI, HTTPException, status, Path, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from db import get_db_connection

app = FastAPI(
    title="Week 2 FastAPI",
    description="A minimal FastAPI application for Week 2 bootstrapping with PostgreSQL.",
    version="1.0.0"
)

# CORS Configuration
origins = [
    "http://localhost:5173",
    "http://localhost:4200",
    "http://localhost:3000",
    "http://localhost:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Startup routine to ensure schema has completed column
@app.on_event("startup")
def startup_db_check():
    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS items (
                        id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                        name VARCHAR(100) NOT NULL,
                        completed BOOLEAN NOT NULL DEFAULT FALSE,
                        created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
                        updated_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
                    );
                """)
                cur.execute("""
                    ALTER TABLE items ADD COLUMN IF NOT EXISTS completed BOOLEAN NOT NULL DEFAULT FALSE;
                """)
                conn.commit()
    except Exception as e:
        print(f"Database startup check note: {e}")

# Pydantic models
class ItemCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    completed: Optional[bool] = False

class ItemUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    completed: Optional[bool] = None

class Item(BaseModel):
    id: int
    name: str
    completed: bool = False

@app.get("/health")
def health_check():
    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1;")
                cur.fetchone()
        return {
            "status": "ok",
            "message": "Week 2 FastAPI is running",
            "database": "connected"
        }
    except Exception:
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={
                "status": "error",
                "database": "disconnected"
            }
        )

@app.get("/items", response_model=List[Item])
def get_items():
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, name, completed, created_at, updated_at
                FROM items
                ORDER BY id;
            """)
            return cur.fetchall()

@app.get("/items/{id}", response_model=Item)
def get_item(id: int = Path(..., gt=0)):
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, name, completed, created_at, updated_at
                FROM items
                WHERE id = %s;
            """, (id,))
            row = cur.fetchone()
            if not row:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Item not found"
                )
            return row

@app.post("/items", response_model=Item, status_code=status.HTTP_201_CREATED)
def create_item(item_in: ItemCreate):
    completed_val = item_in.completed if item_in.completed is not None else False
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO items (name, completed)
                VALUES (%s, %s)
                RETURNING id, name, completed, created_at, updated_at;
            """, (item_in.name, completed_val))
            row = cur.fetchone()
            conn.commit()
            return row

@app.put("/items/{id}", response_model=Item)
def update_item(item_in: ItemUpdate, id: int = Path(..., gt=0)):
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                UPDATE items
                SET name = COALESCE(%s, name),
                    completed = COALESCE(%s, completed),
                    updated_at = CURRENT_TIMESTAMP
                WHERE id = %s
                RETURNING id, name, completed, created_at, updated_at;
            """, (item_in.name, item_in.completed, id))
            row = cur.fetchone()
            if not row:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Item not found"
                )
            conn.commit()
            return row

@app.delete("/items/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(id: int = Path(..., gt=0)):
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                DELETE FROM items
                WHERE id = %s
                RETURNING id;
            """, (id,))
            row = cur.fetchone()
            if not row:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Item not found"
                )
            conn.commit()
            return Response(status_code=status.HTTP_204_NO_CONTENT)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)

