from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from db import get_conn
from resumes import router as resumes_router
from security import (hash_password, verify_password,
                      create_token, get_current_user)
from jobs import router as jobs_router
from seeker import router as seeker_router
from employer import router as employer_router
from companies import router as companies_router
from admin import router as admin_router
from google_auth import router as google_router
from logos import router as logos_router
from notifications import router as notifications_router
from interviews import router as interviews_router
from ratings import router as ratings_router

app = FastAPI(title="Job Portal API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(jobs_router)
app.include_router(seeker_router)
app.include_router(employer_router)
app.include_router(resumes_router)
app.include_router(companies_router)
app.include_router(admin_router)
app.include_router(google_router)
app.include_router(logos_router)
app.include_router(notifications_router)
app.include_router(interviews_router)
app.include_router(ratings_router)

class LoginIn(BaseModel):
    email: str
    password: str


class RegisterIn(BaseModel):
    name: str
    email: str
    password: str
    role: str  # "seeker" ya "employer"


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


@app.post("/api/auth/register")
def register(data: RegisterIn):
    email = data.email.strip().lower()
    name = data.name.strip()

    if data.role not in ("seeker", "employer"):
        raise HTTPException(400, "Role must be 'seeker' or 'employer'")
    if len(data.password) < 6:
        raise HTTPException(400, "Password must be at least 6 characters")
    if not name or "@" not in email:
        raise HTTPException(400, "Name and a valid email are required")

    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT user_id FROM users WHERE email=%s", (email,))
            if cur.fetchone():
                raise HTTPException(409, "Email already registered")

            cur.execute(
                "INSERT INTO users (email, password, name, role, is_active) "
                "VALUES (%s, %s, %s, %s, 1)",
                (email, hash_password(data.password), name, data.role),
            )
            user_id = cur.lastrowid

            if data.role == "seeker":
                parts = name.split(" ", 1)
                first = parts[0]
                last = parts[1] if len(parts) > 1 else "-"
                cur.execute(
                    "INSERT INTO job_seekers (user_id, first_name, last_name, email) "
                    "VALUES (%s, %s, %s, %s)",
                    (user_id, first, last, email),
                )
            else:
                cur.execute(
                    "INSERT INTO employers (user_id, company_name, email) "
                    "VALUES (%s, %s, %s)",
                    (user_id, name, email),
                )
    finally:
        conn.close()

    return {
        "token": create_token(user_id, data.role),
        "user": {"user_id": user_id, "name": name,
                 "email": email, "role": data.role},
    }


@app.post("/api/auth/login")
def login(data: LoginIn):
    email = data.email.strip().lower()

    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM users WHERE email=%s", (email,))
            user = cur.fetchone()

            if not user or not verify_password(data.password, user["password"]):
                raise HTTPException(401, "Invalid email or password")
            if not user["is_active"]:
                raise HTTPException(403, "Account is deactivated")

            cur.execute("UPDATE users SET last_login=NOW() WHERE user_id=%s",
                        (user["user_id"],))
    finally:
        conn.close()

    return {
        "token": create_token(user["user_id"], user["role"]),
        "user": {"user_id": user["user_id"], "name": user["name"],
                 "email": user["email"], "role": user["role"]},
    }


@app.get("/api/auth/me")
def me(user=Depends(get_current_user)):
    return user