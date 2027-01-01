"use client";
import Link from "next/link";
import { useState } from "react";
import { useAuth } from "@/lib/auth";
import NotificationBell from "@/components/NotificationBell";

const links = [
  { href: "/", label: "Home" },
  { href: "/jobs", label: "Find Jobs" },
  { href: "/companies", label: "Companies" },
  { href: "/about", label: "About" },
];

export default function Navbar() {
  const [open, setOpen] = useState(false);
  const { user, logout, loading } = useAuth();

  const dashboard =
    user?.role === "admin"
      ? "/admin"
      : user?.role === "employer"
      ? "/employer/dashboard"
      : "/dashboard";

  return (
    <header className="sticky top-0 z-50 border-b border-ink/5 bg-white/80 backdrop-blur">
      <div className="mx-auto flex max-w-7xl items-center justify-between px-4 py-4">
        <Link href="/" className="text-2xl font-bold">
          Job<span className="text-gradient">Portal</span>
        </Link>

        <nav className="hidden items-center gap-8 md:flex">
          {links.map((l) => (
            <Link key={l.href} href={l.href} className="font-medium text-ink/80 hover:text-brand">
              {l.label}
            </Link>
          ))}
          {user && (
            <Link href={dashboard} className="font-medium text-ink/80 hover:text-brand">
              Dashboard
            </Link>
          )}
        </nav>

        <div className="hidden items-center gap-3 md:flex">
          {!loading && !user && (
            <>
              <Link href="/login" className="px-4 py-2 font-medium text-ink/80 hover:text-brand">
                Login
              </Link>
              <Link
                href="/signup"
                className="bg-brand-gradient rounded-full px-6 py-2.5 font-semibold text-white shadow-lg shadow-brand/30 hover:opacity-90"
              >
                Sign Up
              </Link>
            </>
          )}
          {user && (
            <>
              {user.role !== "admin" && <NotificationBell />}
              <span className="font-medium">Hi, {user.name.split(" ")[0]}</span>
              <button
                onClick={logout}
                className="rounded-full border border-ink/15 px-5 py-2 font-medium hover:border-brand hover:text-brand"
              >
                Logout
              </button>
            </>
          )}
        </div>

        <button className="text-3xl md:hidden" onClick={() => setOpen(!open)} aria-label="Menu">
          {open ? "✕" : "☰"}
        </button>
      </div>

      {open && (
        <div className="flex flex-col gap-4 border-t border-ink/5 bg-white px-4 py-4 md:hidden">
          {links.map((l) => (
            <Link key={l.href} href={l.href} onClick={() => setOpen(false)}>
              {l.label}
            </Link>
          ))}
          {user ? (
            <>
              <Link href={dashboard} onClick={() => setOpen(false)}>Dashboard</Link>
              <button onClick={() => { logout(); setOpen(false); }} className="text-left">
                Logout
              </button>
            </>
          ) : (
            <>
              <Link href="/login" onClick={() => setOpen(false)}>Login</Link>
              <Link
                href="/signup"
                onClick={() => setOpen(false)}
                className="bg-brand-gradient rounded-full px-5 py-2.5 text-center font-semibold text-white"
              >
                Sign Up
              </Link>
            </>
          )}
        </div>
      )}
    </header>
  );
}