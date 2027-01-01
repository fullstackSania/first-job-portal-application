from typing import Optional
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from db import get_conn
from security import get_current_user
from notifications import create_notification

router = APIRouter(prefix="/api", tags=["ratings"])

ELIGIBLE_SQL = """
    (a.app_status = 'Hired' OR EXISTS (
        SELECT 1 FROM interviews i
        WHERE i.application_id = a.application_id
          AND i.interview_status = 'Completed'))
"""


class RatingIn(BaseModel):
    rating: int
    review: Optional[str] = None


def validate(data: RatingIn):
    if not 1 <= data.rating <= 5:
        raise HTTPException(400, "Rating must be between 1 and 5")
    if data.review and len(data.review) > 500:
        raise HTTPException(400, "Review must be 500 characters or less")


# ---------- Seeker: applications I can rate ----------
@router.get("/me/rateable")
def seeker_rateable(user=Depends(get_current_user)):
    if user["role"] != "seeker":
        raise HTTPException(403, "Only job seekers can view this")
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(f"""
                SELECT a.application_id, j.title, e.company_name,
                    (SELECT r.rating_value FROM ratings r
                     WHERE r.application_id = a.application_id
                       AND r.from_user_id = %s
                       AND r.rating_type = 'seeker_to_employer') AS my_rating
                FROM applications a
                JOIN jobs j ON j.job_id = a.job_id
                JOIN employers e ON e.employer_id = j.employer_id
                JOIN job_seekers s ON s.seeker_id = a.seeker_id
                WHERE s.user_id = %s AND {ELIGIBLE_SQL}
            """, (user["user_id"], user["user_id"]))
            return {"items": cur.fetchall()}
    finally:
        conn.close()


# ---------- Seeker: rate a company ----------
@router.post("/me/applications/{application_id}/rate")
def seeker_rate(application_id: int, data: RatingIn,
                user=Depends(get_current_user)):
    if user["role"] != "seeker":
        raise HTTPException(403, "Only job seekers can rate companies")
    validate(data)
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(f"""
                SELECT e.employer_id, e.user_id AS employer_user_id,
                       e.company_name, j.title
                FROM applications a
                JOIN jobs j ON j.job_id = a.job_id
                JOIN employers e ON e.employer_id = j.employer_id
                JOIN job_seekers s ON s.seeker_id = a.seeker_id
                WHERE a.application_id = %s AND s.user_id = %s
                  AND {ELIGIBLE_SQL}
            """, (application_id, user["user_id"]))
            row = cur.fetchone()
            if not row:
                raise HTTPException(
                    403, "You can rate only after an interview or being hired")

            cur.execute(
                "SELECT rating_id FROM ratings WHERE application_id=%s "
                "AND from_user_id=%s AND rating_type='seeker_to_employer'",
                (application_id, user["user_id"]))
            if cur.fetchone():
                raise HTTPException(409, "You already rated this company")

            cur.execute(
                "INSERT INTO ratings (from_user_id, to_user_id, application_id,"
                " rating_value, review_text, rating_type) "
                "VALUES (%s,%s,%s,%s,%s,'seeker_to_employer')",
                (user["user_id"], row["employer_user_id"], application_id,
                 data.rating, (data.review or "").strip() or None))

            cur.execute(
                "SELECT ROUND(AVG(rating_value),1) AS avg_r FROM ratings "
                "WHERE to_user_id=%s AND rating_type='seeker_to_employer'",
                (row["employer_user_id"],))
            avg = cur.fetchone()["avg_r"]
            cur.execute("UPDATE employers SET average_rating=%s "
                        "WHERE employer_id=%s", (avg, row["employer_id"]))

            create_notification(
                cur, row["employer_user_id"], "New rating received",
                f"A candidate rated {row['company_name']} "
                f"{data.rating}/5 for {row['title']}.",
                "rating", application_id)
    finally:
        conn.close()
    return {"message": "Thanks for your feedback"}


# ---------- Employer: applicants I can rate ----------
@router.get("/employer/rateable")
def employer_rateable(user=Depends(get_current_user)):
    if user["role"] != "employer":
        raise HTTPException(403, "Only employers can view this")
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(f"""
                SELECT a.application_id, j.title, s.first_name, s.last_name,
                    (SELECT r.rating_value FROM ratings r
                     WHERE r.application_id = a.application_id
                       AND r.from_user_id = %s
                       AND r.rating_type = 'employer_to_seeker') AS my_rating
                FROM applications a
                JOIN jobs j ON j.job_id = a.job_id
                JOIN employers e ON e.employer_id = j.employer_id
                JOIN job_seekers s ON s.seeker_id = a.seeker_id
                WHERE e.user_id = %s AND {ELIGIBLE_SQL}
            """, (user["user_id"], user["user_id"]))
            return {"items": cur.fetchall()}
    finally:
        conn.close()


# ---------- Employer: rate a candidate ----------
@router.post("/employer/applications/{application_id}/rate")
def employer_rate(application_id: int, data: RatingIn,
                  user=Depends(get_current_user)):
    if user["role"] != "employer":
        raise HTTPException(403, "Only employers can rate candidates")
    validate(data)
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(f"""
                SELECT s.user_id AS seeker_user_id, e.company_name, j.title
                FROM applications a
                JOIN jobs j ON j.job_id = a.job_id
                JOIN employers e ON e.employer_id = j.employer_id
                JOIN job_seekers s ON s.seeker_id = a.seeker_id
                WHERE a.application_id = %s AND e.user_id = %s
                  AND {ELIGIBLE_SQL}
            """, (application_id, user["user_id"]))
            row = cur.fetchone()
            if not row:
                raise HTTPException(
                    403, "You can rate only after an interview or hiring")

            cur.execute(
                "SELECT rating_id FROM ratings WHERE application_id=%s "
                "AND from_user_id=%s AND rating_type='employer_to_seeker'",
                (application_id, user["user_id"]))
            if cur.fetchone():
                raise HTTPException(409, "You already rated this candidate")

            cur.execute(
                "INSERT INTO ratings (from_user_id, to_user_id, application_id,"
                " rating_value, review_text, rating_type) "
                "VALUES (%s,%s,%s,%s,%s,'employer_to_seeker')",
                (user["user_id"], row["seeker_user_id"], application_id,
                 data.rating, (data.review or "").strip() or None))

            create_notification(
                cur, row["seeker_user_id"], "New rating received",
                f"{row['company_name']} rated you {data.rating}/5 "
                f"for {row['title']}.",
                "rating", application_id)
    finally:
        conn.close()
    return {"message": "Rating submitted"}


# ---------- Public: company reviews ----------
@router.get("/companies/{employer_id}/reviews")
def company_reviews(employer_id: int):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT user_id FROM employers WHERE employer_id=%s",
                        (employer_id,))
            emp = cur.fetchone()
            if not emp:
                raise HTTPException(404, "Company not found")
            cur.execute("""
                SELECT r.rating_value, r.review_text, r.created_at,
                       u.name AS reviewer
                FROM ratings r JOIN users u ON u.user_id = r.from_user_id
                WHERE r.to_user_id=%s AND r.rating_type='seeker_to_employer'
                ORDER BY r.created_at DESC LIMIT 20
            """, (emp["user_id"],))
            reviews = cur.fetchall()
            cur.execute("""
                SELECT ROUND(AVG(rating_value),1) AS average, COUNT(*) AS total
                FROM ratings
                WHERE to_user_id=%s AND rating_type='seeker_to_employer'
            """, (emp["user_id"],))
            stats = cur.fetchone()
    finally:
        conn.close()
    for r in reviews:
        r["created_at"] = str(r["created_at"])
        parts = (r["reviewer"] or "User").split()
        r["reviewer"] = parts[0] + (f" {parts[-1][0]}." if len(parts) > 1 else "")
    return {
        "average": float(stats["average"]) if stats["average"] else 0,
        "total": stats["total"],
        "reviews": reviews,
    }
