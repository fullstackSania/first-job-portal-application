import os
import secrets
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from google.oauth2 import id_token
from google.auth.transport import requests as g_requests
from dotenv import load_dotenv
from db import get_conn
from security import hash_password, create_token

load_dotenv()
CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")

router = APIRouter(prefix="/api/auth", tags=["auth"])


class GoogleIn(BaseModel):
    credential: str
    role: str = "seeker"


@router.post("/google")
def google_login(data: GoogleIn):
    if not CLIENT_ID:
        raise HTTPException(500, "Google login is not configured")
    if data.role not in ("seeker", "employer"):
        raise HTTPException(400, "Invalid role")

    try:
        info = id_token.verify_oauth2_token(
            data.credential, g_requests.Request(), CLIENT_ID
        )
    except ValueError:
        raise HTTPException(401, "Invalid Google token")

    if not info.get("email_verified"):
        raise HTTPException(401, "Google email not verified")

    email = info["email"].lower()
    name = info.get("name") or email.split("@")[0]

    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM users WHERE email=%s", (email,))
            user = cur.fetchone()

            if user:
                if not user["is_active"]:
                    raise HTTPException(403, "Account is deactivated")
                cur.execute("UPDATE users SET last_login=NOW() WHERE user_id=%s",
                            (user["user_id"],))
                user_id, role, uname = user["user_id"], user["role"], user["name"]
            else:
                cur.execute(
                    "INSERT INTO users (email, password, name, role, is_active) "
                    "VALUES (%s, %s, %s, %s, 1)",
                    (email, hash_password(secrets.token_urlsafe(24)),
                     name, data.role),
                )
                user_id, role, uname = cur.lastrowid, data.role, name

                if role == "seeker":
                    parts = name.split(" ", 1)
                    cur.execute(
                        "INSERT INTO job_seekers (user_id, first_name, last_name, email) "
                        "VALUES (%s, %s, %s, %s)",
                        (user_id, parts[0], parts[1] if len(parts) > 1 else "-", email),
                    )
                else:
                    cur.execute(
                        "INSERT INTO employers (user_id, company_name, email) "
                        "VALUES (%s, %s, %s)", (user_id, name, email),
                    )
    finally:
        conn.close()

    return {
        "token": create_token(user_id, role),
        "user": {"user_id": user_id, "name": uname, "email": email, "role": role},
    }