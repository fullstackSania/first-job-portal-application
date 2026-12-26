import os
import uuid
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from fastapi.responses import FileResponse
from db import get_conn
from security import get_current_user

router = APIRouter(prefix="/api", tags=["logos"])

LOGO_DIR = os.path.join(os.path.dirname(__file__), "..", "uploads", "logos")
os.makedirs(LOGO_DIR, exist_ok=True)

ALLOWED = {".png", ".jpg", ".jpeg", ".webp"}
MAX_SIZE = 2 * 1024 * 1024  # 2 MB
MEDIA = {".png": "image/png", ".jpg": "image/jpeg",
         ".jpeg": "image/jpeg", ".webp": "image/webp"}


@router.post("/employer/logo")
async def upload_logo(file: UploadFile = File(...),
                      user=Depends(get_current_user)):
    if user["role"] != "employer":
        raise HTTPException(403, "Only employers can upload a logo")

    ext = os.path.splitext(file.filename or "")[1].lower()
    if ext not in ALLOWED:
        raise HTTPException(400, "Only PNG, JPG or WEBP images are allowed")

    content = await file.read()
    if len(content) > MAX_SIZE:
        raise HTTPException(400, "Image must be under 2 MB")

    name = f"{uuid.uuid4().hex}{ext}"
    with open(os.path.join(LOGO_DIR, name), "wb") as f:
        f.write(content)

    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT logo_path FROM employers WHERE user_id=%s",
                        (user["user_id"],))
            row = cur.fetchone()
            if not row:
                raise HTTPException(404, "Employer profile not found")
            old = row["logo_path"]
            cur.execute("UPDATE employers SET logo_path=%s WHERE user_id=%s",
                        (name, user["user_id"]))
    finally:
        conn.close()

    if old and not old.startswith("http"):
        p = os.path.join(LOGO_DIR, os.path.basename(old))
        if os.path.exists(p):
            os.remove(p)

    return {"message": "Logo uploaded", "logo": name}


@router.get("/logos/{name}")
def get_logo(name: str):
    path = os.path.join(LOGO_DIR, os.path.basename(name))
    if not os.path.exists(path):
        raise HTTPException(404, "Logo not found")
    ext = os.path.splitext(path)[1].lower()
    return FileResponse(path, media_type=MEDIA.get(ext, "image/png"))