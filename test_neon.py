import psycopg2

DATABASE_URL = "postgresql://neondb_owner:npg_L0DA5JPrYaoN@ep-spring-waterfall-a4ayo6c7-pooler.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

conn = psycopg2.connect(DATABASE_URL)
cur = conn.cursor()

print("✅ Connected to Neon DB")

# -------------------------------
# CREATE TABLE
# -------------------------------
cur.execute("""
CREATE TABLE IF NOT EXISTS todos (
    id SERIAL PRIMARY KEY,
    title VARCHAR(100),
    description TEXT
);
""")
conn.commit()
print("✅ Table Created")

# -------------------------------
# INSERT (CREATE)
# -------------------------------
# -------------------------------
# INSERT (CREATE)
# -------------------------------
cur.execute(
    "INSERT INTO todos (title, description) VALUES (%s, %s) RETURNING id;",
    ("Learn Python", "Practice CRUD operations")
)
inserted_id = cur.fetchone()[0]
conn.commit()
print(f"✅ Data Inserted with ID: {inserted_id}")

# -------------------------------
# READ AFTER INSERT
# -------------------------------
cur.execute("SELECT * FROM todos;")
rows = cur.fetchall()

print("📌 Records After Insert:")
for row in rows:
    print(row)

# -------------------------------
# UPDATE
# -------------------------------
cur.execute(
    "UPDATE todos SET title=%s WHERE id=%s",
    ("Learn FastAPI", inserted_id)
)
conn.commit()
print("✅ Data Updated")

# -------------------------------
# READ AFTER UPDATE
# -------------------------------
cur.execute("SELECT * FROM todos;")
print("📌 Records After Update:")
for row in cur.fetchall():
    print(row)

# -------------------------------
# DELETE
# -------------------------------
cur.execute("DELETE FROM todos WHERE id=%s", (inserted_id,))
conn.commit()
print("✅ Data Deleted")

# -------------------------------
# FINAL READ
# -------------------------------
cur.execute("SELECT * FROM todos;")
print("📌 Records After Delete:")
print(cur.fetchall())