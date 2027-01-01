from datetime import datetime
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from db import get_conn
from security import get_current_user
from notifications import create_notification

router = APIRouter(prefix="/api", tags=["interviews"])

STATUSES = ("Scheduled", "Completed", "Cancelled")
RESULTS = ("Pending", "Passed", "Failed")


class InterviewIn(BaseModel):
    scheduled_date: str            # YYYY-MM-DD
    scheduled_time: str            # HH:MM
    duration_minutes: int = 60
    interview_type: str = "Online"
    meeting_link: Optional[str] = None
    interview_location: Optional[str] = None
    interviewer_name: Optional[str] = None
    notes: Optional[str] = None


class InterviewStatusIn(BaseModel):
    status: str
    feedback: Optional[str] = None
    result: Optional[str] = None   # Pending / Passed / Failed


def employer_owns_application(cur, application_id, user_id):
    cur.execute("""
        SELECT a.application_id, a.seeker_id, j.title, e.company_name,
               s.user_id AS seeker_user_id
        FROM applications a
        JOIN jobs j ON j.job_id = a.job_id
        JOIN employers e ON e.employer_id = j.employer_id
        JOIN job_seekers s ON s.seeker_id = a.seeker_id
        WHERE a.application_id=%s AND e.user_id=%s
    """, (application_id, user_id))
    row = cur.fetchone()
    if not row:
        raise HTTPException(404, "Application not found")
    return row


# ---------- Employer: schedule ----------
@router.post("/employer/applications/{application_id}/interview")
def schedule_interview(application_id: int, data: InterviewIn,
                       user=Depends(get_current_user)):
    if user["role"] != "employer":
        raise HTTPException(403, "Only employers can schedule interviews")
    if data.interview_type not in ("Online", "On-site", "Phone"):
        raise HTTPException(400, "Invalid interview type")

    try:
        when = datetime.strptime(
            f"{data.scheduled_date} {data.scheduled_time}", "%Y-%m-%d %H:%M"
        )
    except ValueError:
        raise HTTPException(400, "Invalid date or time format")
    if when <= datetime.now():
        raise HTTPException(400, "Interview date and time must be in the future")
    if not 15 <= data.duration_minutes <= 240:
        raise HTTPException(400, "Duration must be between 15 and 240 minutes")
    if data.interview_type == "Online" and not data.meeting_link:
        raise HTTPException(400, "Meeting link is required for online interviews")
    if data.interview_type == "On-site" and not data.interview_location:
        raise HTTPException(400, "Location is required for on-site interviews")

    conn = get_conn()
    try:
        with conn.cursor() as cur:
            app = employer_owns_application(cur, application_id, user["user_id"])

            cur.execute(
                "SELECT interview_id FROM interviews WHERE application_id=%s "
                "AND interview_status='Scheduled'", (application_id,))
            if cur.fetchone():
                raise HTTPException(
                    400, "This candidate already has a scheduled interview")

            cur.execute("""
                INSERT INTO interviews (application_id, scheduled_date,
                    scheduled_time, duration_minutes, interview_type,
                    meeting_link, interview_location, interviewer_name, notes)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """, (application_id, data.scheduled_date, data.scheduled_time,
                  data.duration_minutes, data.interview_type,
                  data.meeting_link, data.interview_location,
                  data.interviewer_name, data.notes))
            interview_id = cur.lastrowid
            cur.execute("UPDATE applications SET app_status='Interview' "
                        "WHERE application_id=%s", (application_id,))
            create_notification(
                cur, app["seeker_user_id"],
                "Interview scheduled",
                f"{app['company_name']} scheduled an interview for "
                f"{app['title']} on {data.scheduled_date} at {data.scheduled_time}.",
                "interview", interview_id,
            )
    finally:
        conn.close()
    return {"message": "Interview scheduled", "interview_id": interview_id}


# ---------- Employer: list ----------
@router.get("/employer/interviews")
def employer_interviews(user=Depends(get_current_user)):
    if user["role"] != "employer":
        raise HTTPException(403, "Only employers can view this")
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT i.interview_id, i.application_id, i.scheduled_date,
                       i.scheduled_time, i.duration_minutes, i.interview_type,
                       i.meeting_link, i.interview_location, i.interview_status,
                       i.notes, i.feedback, i.result,
                       j.title, s.first_name, s.last_name
                FROM interviews i
                JOIN applications a ON a.application_id = i.application_id
                JOIN jobs j ON j.job_id = a.job_id
                JOIN employers e ON e.employer_id = j.employer_id
                JOIN job_seekers s ON s.seeker_id = a.seeker_id
                WHERE e.user_id=%s
                ORDER BY i.scheduled_date DESC, i.scheduled_time DESC
            """, (user["user_id"],))
            rows = cur.fetchall()
    finally:
        conn.close()
    for r in rows:
        r["scheduled_date"] = str(r["scheduled_date"])
        r["scheduled_time"] = str(r["scheduled_time"])[:5]
    return {"interviews": rows}


# ---------- Employer: complete / cancel ----------
@router.put("/employer/interviews/{interview_id}/status")
def update_interview(interview_id: int, data: InterviewStatusIn,
                     user=Depends(get_current_user)):
    if user["role"] != "employer":
        raise HTTPException(403, "Only employers can do this")
    if data.status not in STATUSES:
        raise HTTPException(400, f"Status must be one of {STATUSES}")
    if data.result is not None and data.result not in RESULTS:
        raise HTTPException(400, f"Result must be one of {RESULTS}")

    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT application_id, interview_status "
                        "FROM interviews WHERE interview_id=%s", (interview_id,))
            row = cur.fetchone()
            if not row:
                raise HTTPException(404, "Interview not found")
            if row["interview_status"] != "Scheduled":
                raise HTTPException(
                    400, "Only a scheduled interview can be updated")
            app = employer_owns_application(cur, row["application_id"],
                                            user["user_id"])
            cur.execute("""
                UPDATE interviews SET interview_status=%s,
                    feedback=COALESCE(%s, feedback),
                    result=COALESCE(%s, result)
                WHERE interview_id=%s
            """, (data.status, data.feedback, data.result, interview_id))
            if data.status == "Cancelled":
                create_notification(
                    cur, app["seeker_user_id"], "Interview cancelled",
                    f"Your interview for {app['title']} at "
                    f"{app['company_name']} was cancelled.",
                    "interview", interview_id)
    finally:
        conn.close()
    return {"message": "Interview updated", "status": data.status}


# ---------- Seeker: my interviews ----------
@router.get("/me/interviews")
def my_interviews(user=Depends(get_current_user)):
    if user["role"] != "seeker":
        raise HTTPException(403, "Only job seekers can view this")
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT i.interview_id, i.scheduled_date, i.scheduled_time,
                       i.duration_minutes, i.interview_type, i.meeting_link,
                       i.interview_location, i.interview_status,
                       i.interviewer_name, i.notes,
                       j.title, e.company_name
                FROM interviews i
                JOIN applications a ON a.application_id = i.application_id
                JOIN job_seekers s ON s.seeker_id = a.seeker_id
                JOIN jobs j ON j.job_id = a.job_id
                JOIN employers e ON e.employer_id = j.employer_id
                WHERE s.user_id=%s
                ORDER BY i.scheduled_date DESC, i.scheduled_time DESC
            """, (user["user_id"],))
            rows = cur.fetchall()
    finally:
        conn.close()
    for r in rows:
        r["scheduled_date"] = str(r["scheduled_date"])
        r["scheduled_time"] = str(r["scheduled_time"])[:5]
    return {"interviews": rows}