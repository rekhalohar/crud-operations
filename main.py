from fastapi import FastAPI, HTTPException
from db import get_connection
from models import Todo

app = FastAPI()

# -------------------------------
# CREATE TABLE (run once)
# -------------------------------
@app.on_event("startup")
def startup():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS todos (
        id SERIAL PRIMARY KEY,
        title VARCHAR(100),
        description TEXT
    );
    """)
    conn.commit()
    cur.close()
    conn.close()
    print("✅ Table Ready")

# -------------------------------
# CREATE (POST)
# -------------------------------
@app.post("/todos")
def create_todo(todo: Todo):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO todos (title, description) VALUES (%s, %s) RETURNING id;",
        (todo.title, todo.description)
    )
    new_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return {"id": new_id, "message": "Todo created"}

# -------------------------------
# READ ALL (GET)
# -------------------------------
@app.get("/todos")
def get_todos():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM todos;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

# -------------------------------
# READ ONE (GET)
# -------------------------------
@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM todos WHERE id=%s;", (todo_id,))
    row = cur.fetchone()
    cur.close()
    conn.close()

    if not row:
        raise HTTPException(status_code=404, detail="Todo not found")

    return row

# -------------------------------
# UPDATE (PUT)
# -------------------------------
@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, todo: Todo):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE todos SET title=%s, description=%s WHERE id=%s;",
        (todo.title, todo.description, todo_id)
    )
    conn.commit()
    cur.close()
    conn.close()
    return {"message": "Todo updated"}

# -------------------------------
# DELETE (DELETE)
# -------------------------------
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM todos WHERE id=%s;", (todo_id,))
    conn.commit()
    cur.close()
    conn.close()
    return {"message": "Todo deleted"}