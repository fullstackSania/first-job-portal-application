from fastapi import APIRouter, HTTPException
from db import get_conn

router = APIRouter(prefix="/api/companies", tags=["companies"])


@router.get("")
def list_companies():
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT e.employer_id, e.company_name, e.industry, e.location,
                       e.company_description, e.logo_path, e.is_verified,
                       COUNT(j.job_id) AS open_jobs
                FROM employers e
                LEFT JOIN jobs j
                  ON j.employer_id = e.employer_id AND j.is_active = 1
                GROUP BY e.employer_id
                ORDER BY open_jobs DESC, e.company_name
            """)
            return {"companies": cur.fetchall()}
    finally:
        conn.close()


@router.get("/{employer_id}")
def company_detail(employer_id: int):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT employer_id, company_name, industry, location,
                       company_description, logo_path, website_url,
                       company_size, founded_year, linkedin_url, is_verified
                FROM employers WHERE employer_id=%s
            """, (employer_id,))
            company = cur.fetchone()
            if not company:
                raise HTTPException(404, "Company not found")

            cur.execute("""
                SELECT job_id, title, location, job_type, category,
                       salary_min, salary_max, is_featured, posted_date
                FROM jobs WHERE employer_id=%s AND is_active=1
                ORDER BY posted_date DESC
            """, (employer_id,))
            jobs = cur.fetchall()
    finally:
        conn.close()
    return {"company": company, "jobs": jobs}