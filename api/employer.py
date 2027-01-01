from typing import Optional
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from db import get_conn
from security import get_current_user
from notifications import create_notification

router = APIRouter(prefix="/api/employer", tags=["employer"])

STATUSES = ("Applied", "Shortlisted", "Interview", "Rejected", "Hired")


def get_employer_id(cur, user):
    if user["role"] != "employer":
        raise HTTPException(403, "Only employers can do this")
    cur.execute("SELECT employer_id FROM employers WHERE user_id=%s",
                (user["user_id"],))
    row = cur.fetchone()
    if not row:
        raise HTTPException(404, "Employer profile not found")
    return row["employer_id"]


def check_job_owner(cur, job_id, employer_id):
    cur.execute("SELECT job_id FROM jobs WHERE job_id=%s AND employer_id=%s",
                (job_id, employer_id))
    if not cur.fetchone():
        raise HTTPException(404, "Job not found")


class CompanyIn(BaseModel):
    company_name: str
    industry: Optional[str] = None
    location: Optional[str] = None
    contact_phone: Optional[str] = None
    company_description: Optional[str] = None
    website_url: Optional[str] = None
    company_size: Optional[str] = None
    founded_year: Optional[int] = None
    linkedin_url: Optional[str] = None


class JobIn(BaseModel):
    title: str
    description: str
    requirements: str
    location: Optional[str] = None
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    job_type: str = "Full-time"
    category: Optional[str] = None
    skills_required: Optional[str] = None
    experience_required: Optional[str] = None
    education_required: Optional[str] = None
    closing_date: Optional[str] = None  # "YYYY-MM-DD"


class StatusIn(BaseModel):
    status: str


# ---------- Company profile ----------
@router.get("/profile")
def get_company(user=Depends(get_current_user)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            eid = get_employer_id(cur, user)
            cur.execute("SELECT * FROM employers WHERE employer_id=%s", (eid,))
            return cur.fetchone()
    finally:
        conn.close()


@router.put("/profile")
def update_company(data: CompanyIn, user=Depends(get_current_user)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            eid = get_employer_id(cur, user)
            cur.execute("""
                UPDATE employers SET company_name=%s, industry=%s, location=%s,
                    contact_phone=%s, company_description=%s, website_url=%s,
                    company_size=%s, founded_year=%s, linkedin_url=%s
                WHERE employer_id=%s
            """, (data.company_name, data.industry, data.location,
                  data.contact_phone, data.company_description,
                  data.website_url, data.company_size, data.founded_year,
                  data.linkedin_url, eid))
    finally:
        conn.close()
    return {"message": "Company profile updated"}


# ---------- Jobs ----------
@router.post("/jobs")
def post_job(data: JobIn, user=Depends(get_current_user)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            eid = get_employer_id(cur, user)
            cur.execute("""
                INSERT INTO jobs (employer_id, title, description, requirements,
                    location, salary_min, salary_max, job_type, category,
                    skills_required, experience_required, education_required,
                    closing_date)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """, (eid, data.title, data.description, data.requirements,
                  data.location, data.salary_min, data.salary_max,
                  data.job_type, data.category, data.skills_required,
                  data.experience_required, data.education_required,
                  data.closing_date or None))
            job_id = cur.lastrowid
            cur.execute("UPDATE employers SET total_jobs_posted = "
                        "total_jobs_posted + 1 WHERE employer_id=%s", (eid,))
    finally:
        conn.close()
    return {"message": "Job posted", "job_id": job_id}


@router.get("/jobs")
def my_jobs(user=Depends(get_current_user)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            eid = get_employer_id(cur, user)
            cur.execute("""
                SELECT job_id, title, location, job_type, category, is_active,
                       is_featured, views_count, applications_count,
                       posted_date, closing_date
                FROM jobs WHERE employer_id=%s ORDER BY posted_date DESC
            """, (eid,))
            return {"jobs": cur.fetchall()}
    finally:
        conn.close()


@router.get("/jobs/{job_id}")
def get_my_job(job_id: int, user=Depends(get_current_user)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            eid = get_employer_id(cur, user)
            check_job_owner(cur, job_id, eid)
            cur.execute("""
                SELECT job_id, title, description, requirements, location,
                       salary_min, salary_max, job_type, category,
                       skills_required, experience_required,
                       education_required, closing_date
                FROM jobs WHERE job_id=%s
            """, (job_id,))
            job = cur.fetchone()
            if job and job["closing_date"]:
                job["closing_date"] = str(job["closing_date"])
            return job
    finally:
        conn.close()


@router.put("/jobs/{job_id}")
def update_job(job_id: int, data: JobIn, user=Depends(get_current_user)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            eid = get_employer_id(cur, user)
            check_job_owner(cur, job_id, eid)
            cur.execute("""
                UPDATE jobs SET title=%s, description=%s, requirements=%s,
                    location=%s, salary_min=%s, salary_max=%s, job_type=%s,
                    category=%s, skills_required=%s, experience_required=%s,
                    education_required=%s, closing_date=%s
                WHERE job_id=%s
            """, (data.title, data.description, data.requirements,
                  data.location, data.salary_min, data.salary_max,
                  data.job_type, data.category, data.skills_required,
                  data.experience_required, data.education_required,
                  data.closing_date or None, job_id))
    finally:
        conn.close()
    return {"message": "Job updated"}


@router.put("/jobs/{job_id}/toggle")
def toggle_job(job_id: int, user=Depends(get_current_user)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            eid = get_employer_id(cur, user)
            check_job_owner(cur, job_id, eid)
            cur.execute("UPDATE jobs SET is_active = 1 - is_active "
                        "WHERE job_id=%s", (job_id,))
            cur.execute("SELECT is_active FROM jobs WHERE job_id=%s", (job_id,))
            active = cur.fetchone()["is_active"]
    finally:
        conn.close()
    return {"is_active": active}


@router.delete("/jobs/{job_id}")
def delete_job(job_id: int, user=Depends(get_current_user)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            eid = get_employer_id(cur, user)
            check_job_owner(cur, job_id, eid)
            cur.execute("DELETE FROM applications WHERE job_id=%s", (job_id,))
            cur.execute("DELETE FROM saved_jobs WHERE job_id=%s", (job_id,))
            cur.execute("DELETE FROM jobs WHERE job_id=%s", (job_id,))
    finally:
        conn.close()
    return {"message": "Job deleted"}


# ---------- Applicants ----------
@router.get("/jobs/{job_id}/applications")
def job_applications(job_id: int, user=Depends(get_current_user)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            eid = get_employer_id(cur, user)
            check_job_owner(cur, job_id, eid)
            cur.execute("""
                SELECT a.application_id, a.app_status, a.applied_date,
                       a.cover_letter, s.seeker_id, s.first_name, s.last_name,
                       s.email, s.phone, s.city, s.skills, s.experience_years,
                       s.education, s.certifications, s.resume_filename,
                       s.linkedin_url, s.github_url
                FROM applications a
                JOIN job_seekers s ON s.seeker_id = a.seeker_id
                WHERE a.job_id=%s ORDER BY a.applied_date DESC
            """, (job_id,))
            return {"applications": cur.fetchall()}
    finally:
        conn.close()


@router.put("/applications/{application_id}/status")
def update_status(application_id: int, data: StatusIn,
                  user=Depends(get_current_user)):
    if data.status not in STATUSES:
        raise HTTPException(400, f"Status must be one of {STATUSES}")
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            eid = get_employer_id(cur, user)
            cur.execute("""
                SELECT a.application_id FROM applications a
                JOIN jobs j ON j.job_id = a.job_id
                WHERE a.application_id=%s AND j.employer_id=%s
            """, (application_id, eid))
            if not cur.fetchone():
                raise HTTPException(404, "Application not found")
            cur.execute("UPDATE applications SET app_status=%s "
                        "WHERE application_id=%s",
                        (data.status, application_id))

            cur.execute("""
                SELECT s.user_id AS seeker_user_id, j.title, e.company_name
                FROM applications a
                JOIN jobs j ON j.job_id = a.job_id
                JOIN employers e ON e.employer_id = j.employer_id
                JOIN job_seekers s ON s.seeker_id = a.seeker_id
                WHERE a.application_id=%s
            """, (application_id,))
            info = cur.fetchone()
            if info:
                create_notification(
                    cur, info["seeker_user_id"], "Application update",
                    f"Your application for {info['title']} at "
                    f"{info['company_name']} is now: {data.status}.",
                    "application", application_id)
    finally:
        conn.close()
    return {"message": "Status updated", "status": data.status}