import os
import uuid
from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from fastapi.responses import FileResponse
from db import get_conn
from security import get_current_user

router = APIRouter(prefix="/api", tags=["resumes"])

UPLOAD_DIR = os.path.join(os.path.dirname(__file__), "..", "uploads", "resumes")
os.makedirs(UPLOAD_DIR, exist_ok=True)

ALLOWED = {".pdf", ".docx"}
MAX_SIZE = 5 * 1024 * 1024  # 5 MB


@router.post("/me/resume")
async def upload_resume(file: UploadFile = File(...),
                        user=Depends(get_current_user)):
    if user["role"] != "seeker":
        raise HTTPException(403, "Only job seekers can upload resumes")

    ext = os.path.splitext(file.filename or "")[1].lower()
    if ext not in ALLOWED:
        raise HTTPException(400, "Only PDF or DOCX files are allowed")

    content = await file.read()
    if len(content) > MAX_SIZE:
        raise HTTPException(400, "File must be under 5 MB")

    saved_name = f"{uuid.uuid4().hex}{ext}"
    path = os.path.join(UPLOAD_DIR, saved_name)
    with open(path, "wb") as f:
        f.write(content)

    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT resume_path FROM job_seekers WHERE user_id=%s",
                        (user["user_id"],))
            row = cur.fetchone()
            if not row:
                raise HTTPException(404, "Seeker profile not found")
            old = row["resume_path"]
            cur.execute(
                "UPDATE job_seekers SET resume_path=%s, resume_filename=%s "
                "WHERE user_id=%s",
                (saved_name, file.filename, user["user_id"]),
            )
    finally:
        conn.close()

    if old:
        old_path = os.path.join(UPLOAD_DIR, os.path.basename(old))
        if os.path.exists(old_path):
            os.remove(old_path)

    return {"message": "Resume uploaded", "filename": file.filename}


@router.get("/employer/resume/{seeker_id}")
def download_resume(seeker_id: int, user=Depends(get_current_user)):
    if user["role"] != "employer":
        raise HTTPException(403, "Only employers can download resumes")

    conn = get_conn()
    try:
        with conn.cursor() as cur:
            # sirf wahi employer jiski job par is seeker ne apply kiya
            cur.execute("""
                SELECT s.resume_path, s.resume_filename
                FROM job_seekers s
                JOIN applications a ON a.seeker_id = s.seeker_id
                JOIN jobs j ON j.job_id = a.job_id
                JOIN employers e ON e.employer_id = j.employer_id
                WHERE s.seeker_id=%s AND e.user_id=%s LIMIT 1
            """, (seeker_id, user["user_id"]))
            row = cur.fetchone()
    finally:
        conn.close()

    if not row or not row["resume_path"]:
        raise HTTPException(404, "Resume not found")

    path = os.path.join(UPLOAD_DIR, os.path.basename(row["resume_path"]))
    if not os.path.exists(path):
        raise HTTPException(404, "Resume file missing")

    return FileResponse(path, filename=row["resume_filename"] or "resume")