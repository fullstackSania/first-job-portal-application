from fastapi import APIRouter, Depends, HTTPException
from db import get_conn
from security import get_current_user

router = APIRouter(prefix="/api/admin", tags=["admin"])


def require_admin(user=Depends(get_current_user)):
    if user["role"] != "admin":
        raise HTTPException(403, "Admin access only")
    return user


@router.get("/stats")
def stats(admin=Depends(require_admin)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) AS n FROM users")
            users = cur.fetchone()["n"]
            cur.execute("SELECT COUNT(*) AS n FROM jobs")
            jobs = cur.fetchone()["n"]
            cur.execute("SELECT COUNT(*) AS n FROM applications")
            applications = cur.fetchone()["n"]
            cur.execute("SELECT COUNT(*) AS n FROM employers WHERE is_verified=1")
            verified = cur.fetchone()["n"]

            cur.execute("SELECT role AS name, COUNT(*) AS value FROM users GROUP BY role")
            users_by_role = cur.fetchall()

            cur.execute("SELECT app_status AS name, COUNT(*) AS value "
                        "FROM applications GROUP BY app_status")
            apps_by_status = cur.fetchall()

            cur.execute("SELECT COALESCE(NULLIF(category,''),'Other') AS name, "
                        "COUNT(*) AS value FROM jobs GROUP BY name "
                        "ORDER BY value DESC")
            jobs_by_category = cur.fetchall()
    finally:
        conn.close()
    return {
        "users": users, "jobs": jobs, "applications": applications,
        "verified_employers": verified,
        "users_by_role": users_by_role,
        "apps_by_status": apps_by_status,
        "jobs_by_category": jobs_by_category,
    }


@router.get("/users")
def list_users(admin=Depends(require_admin)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT u.user_id, u.name, u.email, u.role, u.is_active,
                       u.created_at, u.last_login,
                       e.employer_id, e.is_verified
                FROM users u
                LEFT JOIN employers e ON e.user_id = u.user_id
                ORDER BY u.created_at DESC
            """)
            return {"users": cur.fetchall()}
    finally:
        conn.close()


@router.put("/users/{user_id}/toggle")
def toggle_user(user_id: int, admin=Depends(require_admin)):
    if user_id == admin["user_id"]:
        raise HTTPException(400, "You cannot deactivate your own account")
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("UPDATE users SET is_active = 1 - is_active "
                        "WHERE user_id=%s", (user_id,))
            cur.execute("SELECT is_active FROM users WHERE user_id=%s", (user_id,))
            row = cur.fetchone()
            if not row:
                raise HTTPException(404, "User not found")
    finally:
        conn.close()
    return {"is_active": row["is_active"]}


@router.put("/employers/{employer_id}/verify")
def toggle_verify(employer_id: int, admin=Depends(require_admin)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("UPDATE employers SET is_verified = 1 - is_verified "
                        "WHERE employer_id=%s", (employer_id,))
            cur.execute("SELECT is_verified FROM employers WHERE employer_id=%s",
                        (employer_id,))
            row = cur.fetchone()
            if not row:
                raise HTTPException(404, "Employer not found")
    finally:
        conn.close()
    return {"is_verified": row["is_verified"]}


@router.get("/jobs")
def list_jobs(admin=Depends(require_admin)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT j.job_id, j.title, j.location, j.job_type, j.is_active,
                       j.applications_count, j.posted_date, e.company_name
                FROM jobs j JOIN employers e ON e.employer_id = j.employer_id
                ORDER BY j.posted_date DESC
            """)
            return {"jobs": cur.fetchall()}
    finally:
        conn.close()


@router.delete("/jobs/{job_id}")
def delete_job(job_id: int, admin=Depends(require_admin)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM applications WHERE job_id=%s", (job_id,))
            cur.execute("DELETE FROM saved_jobs WHERE job_id=%s", (job_id,))
            cur.execute("DELETE FROM jobs WHERE job_id=%s", (job_id,))
    finally:
        conn.close()
    return {"message": "Job deleted"}