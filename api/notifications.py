from fastapi import APIRouter, Depends
from db import get_conn
from security import get_current_user

router = APIRouter(prefix="/api/notifications", tags=["notifications"])


def create_notification(cur, user_id, title, message,
                        ntype="system", related_id=None):
    """Doosri files se call hota hai (same DB connection/cursor)."""
    cur.execute(
        "INSERT INTO notifications (user_id, title, message_text, "
        "notification_type, related_id) VALUES (%s, %s, %s, %s, %s)",
        (user_id, title, message, ntype, related_id),
    )


@router.get("")
def my_notifications(user=Depends(get_current_user)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT notification_id, title, message_text, notification_type,
                       is_read, related_id, created_at
                FROM notifications WHERE user_id=%s
                ORDER BY created_at DESC LIMIT 30
            """, (user["user_id"],))
            items = cur.fetchall()
            cur.execute("SELECT COUNT(*) AS n FROM notifications "
                        "WHERE user_id=%s AND is_read=0", (user["user_id"],))
            unread = cur.fetchone()["n"]
    finally:
        conn.close()
    return {"unread": unread, "notifications": items}


@router.put("/read-all")
def mark_all_read(user=Depends(get_current_user)):
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("UPDATE notifications SET is_read=1 WHERE user_id=%s",
                        (user["user_id"],))
    finally:
        conn.close()
    return {"message": "All marked as read"}