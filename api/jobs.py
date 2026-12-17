from typing import Optional
from fastapi import APIRouter, HTTPException, Query
from db import get_conn

router = APIRouter(prefix="/api/jobs", tags=["jobs"])

BASE_SELECT = """
    SELECT j.job_id, j.title, j.description, j.requirements, j.location,
           j.salary_min, j.salary_max, j.job_type, j.is_featured,
           j.views_count, j.applications_count, j.posted_date,
           j.experience_required, j.education_required, j.category,
           j.skills_required, j.closing_date,
           e.employer_id, e.company_name, e.logo_path, e.industry,
           e.is_verified
    FROM jobs j
    JOIN employers e ON e.employer_id = j.employer_id
"""


@router.get("")
def list_jobs(
    q: Optional[str] = None,
    location: Optional[str] = None,
    category: Optional[str] = None,
    job_type: Optional[str] = None,
    min_salary: Optional[int] = None,
    featured: Optional[bool] = None,
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=50),
):
    where = ["j.is_active = 1"]
    params = []

    if q:
        where.append("(j.title LIKE %s OR j.skills_required LIKE %s "
                     "OR e.company_name LIKE %s)")
        like = f"%{q}%"
        params += [like, like, like]
    if location:
        where.append("j.location LIKE %s")
        params.append(f"%{location}%")
    if category:
        where.append("j.category = %s")
        params.append(category)
    if job_type:
        where.append("j.job_type = %s")
        params.append(job_type)
    if min_salary:
        where.append("j.salary_max >= %s")
        params.append(min_salary)
    if featured:
        where.append("j.is_featured = 1")

    where_sql = " WHERE " + " AND ".join(where)
    offset = (page - 1) * limit

    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT COUNT(*) AS total FROM jobs j "
                "JOIN employers e ON e.employer_id = j.employer_id" + where_sql,
                params,
            )
            total = cur.fetchone()["total"]

            cur.execute(
                BASE_SELECT + where_sql +
                " ORDER BY j.is_featured DESC, j.posted_date DESC "
                "LIMIT %s OFFSET %s",
                params + [limit, offset],
            )
            jobs = cur.fetchall()
    finally:
        conn.close()

    return {
        "total": total,
        "page": page,
        "limit": limit,
        "pages": (total + limit - 1) // limit,
        "jobs": jobs,
    }


@router.get("/meta/filters")
def filter_options():
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT category, COUNT(*) AS count FROM jobs "
                        "WHERE is_active=1 AND category IS NOT NULL "
                        "AND category <> '' GROUP BY category "
                        "ORDER BY count DESC")
            categories = cur.fetchall()

            cur.execute("SELECT DISTINCT location FROM jobs "
                        "WHERE is_active=1 AND location IS NOT NULL "
                        "AND location <> '' ORDER BY location")
            locations = [r["location"] for r in cur.fetchall()]

            cur.execute("SELECT DISTINCT job_type FROM jobs "
                        "WHERE is_active=1 AND job_type IS NOT NULL")
            job_types = [r["job_type"] for r in cur.fetchall()]
    finally:
        conn.close()

    return {"categories": categories, "locations": locations,
            "job_types": job_types}


@router.get("/meta/stats")
def stats():
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT COUNT(*) AS n FROM jobs WHERE is_active=1")
            jobs = cur.fetchone()["n"]
            cur.execute("SELECT COUNT(*) AS n FROM employers")
            companies = cur.fetchone()["n"]
            cur.execute("SELECT COUNT(*) AS n FROM job_seekers")
            seekers = cur.fetchone()["n"]
    finally:
        conn.close()
    return {"jobs": jobs, "companies": companies, "seekers": seekers}


@router.get("/{job_id}")
def job_detail(job_id: int):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(BASE_SELECT + " WHERE j.job_id = %s", (job_id,))
            job = cur.fetchone()
            if not job:
                raise HTTPException(404, "Job not found")

            cur.execute("UPDATE jobs SET views_count = views_count + 1 "
                        "WHERE job_id = %s", (job_id,))

            cur.execute(
                BASE_SELECT +
                " WHERE j.is_active = 1 AND j.job_id <> %s "
                "AND (j.category = %s OR j.employer_id = %s) "
                "ORDER BY j.posted_date DESC LIMIT 3",
                (job_id, job["category"], job["employer_id"]),
            )
            related = cur.fetchall()
    finally:
        conn.close()

    return {"job": job, "related": related}