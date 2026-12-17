from typing import Optional
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from db import get_conn
from security import get_current_user

router = APIRouter(prefix="/api/me", tags=["seeker"])


def get_seeker_id(cur, user):
    if user["role"] != "seeker":
        raise HTTPException(403, "Only job seekers can do this")
    cur.execute("SELECT seeker_id FROM job_seekers WHERE user_id=%s",
                (user["user_id"],))
    row = cur.fetchone()
    if not row:
        raise HTTPException(404, "Seeker profile not found")
    return row["seeker_id"]


class ApplyIn(BaseModel):
    cover_letter: Optional[str] = None


class ProfileIn(BaseModel):
    first_name: str
    last_name: str
    phone: Optional[str] = None
    city: Optional[str] = None
    skills: Optional[str] = None
    experience_years: Optional[float] = 0
    education: Optional[str] = None
    certifications: Optional[str] = None
    linkedin_url: Optional[str] = None
    github_url: Optional[str] = None
    portfolio_url: Optional[str] = None


# ---------- Apply ----------
@router.post("/jobs/{job_id}/apply")
def apply(job_id: int, data: ApplyIn, user=Depends(get_current_user)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            seeker_id = get_seeker_id(cur, user)

            cur.execute("SELECT job_id FROM jobs WHERE job_id=%s AND is_active=1",
                        (job_id,))
            if not cur.fetchone():
                raise HTTPException(404, "Job not found or closed")

            cur.execute("SELECT application_id FROM applications "
                        "WHERE job_id=%s AND seeker_id=%s", (job_id, seeker_id))
            if cur.fetchone():
                raise HTTPException(409, "You already applied to this job")

            cur.execute(
                "INSERT INTO applications (job_id, seeker_id, cover_letter) "
                "VALUES (%s, %s, %s)", (job_id, seeker_id, data.cover_letter))
            cur.execute("UPDATE jobs SET applications_count = applications_count + 1 "
                        "WHERE job_id=%s", (job_id,))
    finally:
        conn.close()
    return {"message": "Application submitted", "status": "Applied"}


# ---------- My applications ----------
@router.get("/applications")
def my_applications(user=Depends(get_current_user)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            seeker_id = get_seeker_id(cur, user)
            cur.execute("""
                SELECT a.application_id, a.app_status, a.applied_date,
                       a.status_updated_at, j.job_id, j.title, j.location,
                       j.job_type, e.company_name
                FROM applications a
                JOIN jobs j ON j.job_id = a.job_id
                JOIN employers e ON e.employer_id = j.employer_id
                WHERE a.seeker_id = %s
                ORDER BY a.applied_date DESC
            """, (seeker_id,))
            rows = cur.fetchall()
    finally:
        conn.close()
    return {"applications": rows}


# ---------- Saved jobs ----------
@router.post("/saved-jobs/{job_id}")
def save_job(job_id: int, user=Depends(get_current_user)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            seeker_id = get_seeker_id(cur, user)
            cur.execute("SELECT job_id FROM jobs WHERE job_id=%s", (job_id,))
            if not cur.fetchone():
                raise HTTPException(404, "Job not found")
            cur.execute("SELECT saved_id FROM saved_jobs "
                        "WHERE job_id=%s AND seeker_id=%s", (job_id, seeker_id))
            if not cur.fetchone():
                cur.execute("INSERT INTO saved_jobs (job_id, seeker_id) "
                            "VALUES (%s, %s)", (job_id, seeker_id))
    finally:
        conn.close()
    return {"message": "Job saved"}


@router.delete("/saved-jobs/{job_id}")
def unsave_job(job_id: int, user=Depends(get_current_user)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            seeker_id = get_seeker_id(cur, user)
            cur.execute("DELETE FROM saved_jobs WHERE job_id=%s AND seeker_id=%s",
                        (job_id, seeker_id))
    finally:
        conn.close()
    return {"message": "Job removed from saved"}


@router.get("/saved-jobs")
def saved_jobs(user=Depends(get_current_user)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            seeker_id = get_seeker_id(cur, user)
            cur.execute("""
                SELECT s.saved_date, j.job_id, j.title, j.location, j.job_type,
                       j.salary_min, j.salary_max, e.company_name
                FROM saved_jobs s
                JOIN jobs j ON j.job_id = s.job_id
                JOIN employers e ON e.employer_id = j.employer_id
                WHERE s.seeker_id = %s
                ORDER BY s.saved_date DESC
            """, (seeker_id,))
            rows = cur.fetchall()
    finally:
        conn.close()
    return {"saved_jobs": rows}


# ---------- Profile ----------
@router.get("/profile")
def get_profile(user=Depends(get_current_user)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            seeker_id = get_seeker_id(cur, user)
            cur.execute("""
                SELECT seeker_id, first_name, last_name, email, phone, city,
                       skills, experience_years, education, certifications,
                       resume_filename, linkedin_url, github_url, portfolio_url,
                       is_profile_complete
                FROM job_seekers WHERE seeker_id=%s
            """, (seeker_id,))
            profile = cur.fetchone()
    finally:
        conn.close()
    return profile


@router.put("/profile")
def update_profile(data: ProfileIn, user=Depends(get_current_user)):
    complete = 1 if (data.phone and data.city and data.skills
                     and data.education) else 0
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            seeker_id = get_seeker_id(cur, user)
            cur.execute("""
                UPDATE job_seekers SET first_name=%s, last_name=%s, phone=%s,
                    city=%s, skills=%s, experience_years=%s, education=%s,
                    certifications=%s, linkedin_url=%s, github_url=%s,
                    portfolio_url=%s, is_profile_complete=%s
                WHERE seeker_id=%s
            """, (data.first_name, data.last_name, data.phone, data.city,
                  data.skills, data.experience_years, data.education,
                  data.certifications, data.linkedin_url, data.github_url,
                  data.portfolio_url, complete, seeker_id))
    finally:
        conn.close()
    return {"message": "Profile updated", "is_profile_complete": complete}