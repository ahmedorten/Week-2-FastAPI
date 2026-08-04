from typing import List
from fastapi import FastAPI, HTTPException, status, Path, Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from db import get_db_connection

app = FastAPI(
    title="Week 2 FastAPI",
    description="A minimal FastAPI application for Week 2 bootstrapping with PostgreSQL.",
    version="1.0.0"
)

# Pydantic models
class ItemCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)

class Item(BaseModel):
    id: int
    name: str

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
                SELECT id, name, created_at, updated_at
                FROM items
                ORDER BY id;
            """)
            return cur.fetchall()

@app.get("/items/{id}", response_model=Item)
def get_item(id: int = Path(..., gt=0)):
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, name, created_at, updated_at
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
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO items (name)
                VALUES (%s)
                RETURNING id, name, created_at, updated_at;
            """, (item_in.name,))
            row = cur.fetchone()
            conn.commit()
            return row

@app.put("/items/{id}", response_model=Item)
def update_item(item_in: ItemCreate, id: int = Path(..., gt=0)):
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                UPDATE items
                SET name = %s, updated_at = CURRENT_TIMESTAMP
                WHERE id = %s
                RETURNING id, name, created_at, updated_at;
            """, (item_in.name, id))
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
