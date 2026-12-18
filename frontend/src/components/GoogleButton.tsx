"use client";
import { useRouter } from "next/navigation";
import { useEffect, useRef, useState } from "react";
import { apiPost, useAuth, User } from "@/lib/auth";

type GoogleId = {
  initialize: (cfg: {
    client_id: string;
    callback: (resp: { credential: string }) => void;
  }) => void;
  renderButton: (el: HTMLElement, opts: Record<string, unknown>) => void;
};

declare global {
  interface Window {
    google?: { accounts: { id: GoogleId } };
  }
}

const CLIENT_ID = process.env.NEXT_PUBLIC_GOOGLE_CLIENT_ID;

export default function GoogleButton({
  label,
  role = "seeker",
}: {
  label: string;
  role?: "seeker" | "employer";
}) {
  const router = useRouter();
  const { login } = useAuth();
  const ref = useRef<HTMLDivElement>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    if (!CLIENT_ID) return;

    const init = () => {
      if (!window.google || !ref.current) return;
      window.google.accounts.id.initialize({
        client_id: CLIENT_ID,
        callback: async (resp) => {
          try {
            const data = await apiPost<{ token: string; user: User }>(
              "/api/auth/google",
              { credential: resp.credential, role }
            );
            login(data.token, data.user);
            router.push(
              data.user.role === "employer" ? "/employer/dashboard" : "/dashboard"
            );
          } catch (e) {
            setError((e as Error).message);
          }
        },
      });
      ref.current.innerHTML = "";
      window.google.accounts.id.renderButton(ref.current, {
        theme: "outline",
        size: "large",
        width: 330,
        text: "continue_with",
      });
    };

    if (window.google) {
      init();
    } else {
      const s = document.createElement("script");
      s.src = "https://accounts.google.com/gsi/client";
      s.async = true;
      s.onload = init;
      document.body.appendChild(s);
    }
  }, [role, login, router]);

  if (!CLIENT_ID) {
    return (
      <button
        type="button"
        onClick={() =>
          alert("Google login abhi setup nahi hua. Client ID .env.local me daalo.")
        }
        className="flex w-full items-center justify-center gap-3 rounded-xl border border-ink/15 py-3 font-medium hover:bg-mist"
      >
        <span className="text-lg font-bold text-brand">G</span> {label}
      </button>
    );
  }

  return (
    <div>
      <div ref={ref} className="flex justify-center" />
      {error && <p className="mt-2 text-sm text-red-600">{error}</p>}
    </div>
  );
}