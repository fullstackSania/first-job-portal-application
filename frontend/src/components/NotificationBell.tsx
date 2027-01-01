"use client";
import { useCallback, useEffect, useState } from "react";
import { API_URL } from "@/lib/api";
import { useAuth } from "@/lib/auth";

type Notice = {
  notification_id: number;
  title: string;
  message_text: string;
  is_read: number;
  created_at: string;
};

export default function NotificationBell() {
  const { token } = useAuth();
  const [items, setItems] = useState<Notice[]>([]);
  const [unread, setUnread] = useState(0);
  const [open, setOpen] = useState(false);

  const load = useCallback(async () => {
    if (!token) return;
    try {
      const res = await fetch(`${API_URL}/api/notifications`, {
        headers: { Authorization: `Bearer ${token}` },
        cache: "no-store",
      });
      if (!res.ok) return;
      const d = await res.json();
      setItems(d.notifications);
      setUnread(d.unread);
    } catch {}
  }, [token]);

  useEffect(() => {
    load();
    const t = setInterval(load, 60000);
    return () => clearInterval(t);
  }, [load]);

  async function toggle() {
    const next = !open;
    setOpen(next);
    if (next && unread > 0 && token) {
      await fetch(`${API_URL}/api/notifications/read-all`, {
        method: "PUT",
        headers: { Authorization: `Bearer ${token}` },
      }).catch(() => {});
      setUnread(0);
    }
  }

  return (
    <div className="relative">
      <button
        onClick={toggle}
        aria-label="Notifications"
        className="relative rounded-full border border-ink/15 px-3 py-2 text-lg hover:border-brand"
      >
        🔔
        {unread > 0 && (
          <span className="absolute -right-1 -top-1 flex h-5 min-w-5 items-center justify-center rounded-full bg-red-500 px-1 text-xs font-bold text-white">
            {unread}
          </span>
        )}
      </button>

      {open && (
        <div className="absolute right-0 z-50 mt-2 max-h-96 w-80 overflow-y-auto rounded-2xl border border-ink/10 bg-white p-2 shadow-xl">
          {items.length === 0 && (
            <p className="p-4 text-center text-sm text-ink/60">No notifications yet.</p>
          )}
          {items.map((n) => (
            <div
              key={n.notification_id}
              className={`rounded-xl p-3 text-sm ${n.is_read ? "" : "bg-mist"}`}
            >
              <div className="font-semibold">{n.title}</div>
              <div className="text-ink/70">{n.message_text}</div>
              <div className="mt-1 text-xs text-ink/40">
                {new Date(n.created_at).toLocaleString()}
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}