import os
import hashlib
import datetime as dt
import bcrypt
import jwt
from dotenv import load_dotenv
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from db import get_conn

load_dotenv()

SECRET = os.getenv("JWT_SECRET", "dev-secret")
ALGO = "HS256"
bearer = HTTPBearer()


def hash_password(pw: str) -> str:
    return bcrypt.hashpw(pw.encode(), bcrypt.gensalt()).decode()


def verify_password(pw: str, stored: str) -> bool:
    # purane users: SHA-256 (64 characters)
    if len(stored) == 64:
        return hashlib.sha256(pw.encode()).hexdigest() == stored
    # naye users: bcrypt
    try:
        return bcrypt.checkpw(pw.encode(), stored.encode())
    except ValueError:
        return False


def create_token(user_id: int, role: str) -> str:
    payload = {
        "sub": str(user_id),
        "role": role,
        "exp": dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=7),
    }
    return jwt.encode(payload, SECRET, algorithm=ALGO)


def get_current_user(cred: HTTPAuthorizationCredentials = Depends(bearer)):
    try:
        data = jwt.decode(cred.credentials, SECRET, algorithms=[ALGO])
    except jwt.PyJWTError:
        raise HTTPException(401, "Invalid or expired token")

    conn = get_conn()
    with conn.cursor() as cur:
        cur.execute(
            "SELECT user_id, email, name, role, is_active FROM users WHERE user_id=%s",
            (int(data["sub"]),),
        )
        user = cur.fetchone()
    conn.close()

    if not user or not user["is_active"]:
        raise HTTPException(401, "User not found or inactive")
    return user