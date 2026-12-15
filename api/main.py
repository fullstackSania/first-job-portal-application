from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from db import get_conn

app = FastAPI(title="Job Portal API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"status": "ok"}

@app.get("/api/health")
def health():
    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute("SHOW TABLES")
        tables = [list(row.values())[0] for row in cur.fetchall()]
    conn.close()
    return {"database": "connected", "tables": tables}