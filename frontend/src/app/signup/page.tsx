"use client";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useState } from "react";
import { apiPost, useAuth, User } from "@/lib/auth";
import GoogleButton from "@/components/GoogleButton";

export default function SignupPage() {
  const router = useRouter();
  const { login } = useAuth();
  const [role, setRole] = useState<"seeker" | "employer">("seeker");
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    setError("");
    if (password.length < 6) {
      setError("Password must be at least 6 characters");
      return;
    }
    setBusy(true);
    try {
      const data = await apiPost<{ token: string; user: User }>(
        "/api/auth/register",
        { name, email, password, role }
      );
      login(data.token, data.user);
      router.push(role === "employer" ? "/employer/dashboard" : "/dashboard");
    } catch (err) {
      const m = (err as Error).message;
      setError(
        m === "Failed to fetch"
          ? "Could not connect to the server. Please try again."
          : m
      );
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="mx-auto max-w-md px-4 py-16">
      <div className="rounded-3xl border border-ink/10 bg-white p-8 shadow-xl shadow-brand/5">
        <h1 className="text-3xl font-bold">
          Create your <span className="text-gradient">account</span>
        </h1>

        <div className="mt-6 grid grid-cols-2 gap-2 rounded-xl bg-mist p-1">
          {(["seeker", "employer"] as const).map((r) => (
            <button
              key={r}
              type="button"
              onClick={() => setRole(r)}
              className={`rounded-lg py-2.5 font-medium ${
                role === r ? "bg-white text-brand shadow" : "text-ink/60"
              }`}
            >
              {r === "seeker" ? "Job Seeker" : "Employer"}
            </button>
          ))}
        </div>

        <div className="mt-6">
          <GoogleButton label="Sign up with Google" role={role} />
        </div>

        <div className="my-6 flex items-center gap-3 text-sm text-ink/40">
          <div className="h-px flex-1 bg-ink/10" /> or <div className="h-px flex-1 bg-ink/10" />
        </div>

        <form onSubmit={submit} className="space-y-4">
          <input
            required
            value={name}
            onChange={(e) => setName(e.target.value)}
            placeholder={role === "employer" ? "Company name" : "Full name"}
            className="w-full rounded-xl border border-ink/15 px-4 py-3 outline-none focus:border-brand"
          />
          <input
            type="email"
            required
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            placeholder="Email"
            className="w-full rounded-xl border border-ink/15 px-4 py-3 outline-none focus:border-brand"
          />
          <input
            type="password"
            required
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            placeholder="Password (min 6 characters)"
            className="w-full rounded-xl border border-ink/15 px-4 py-3 outline-none focus:border-brand"
          />
          {error && <p className="text-sm text-red-600">{error}</p>}
          <button
            disabled={busy}
            className="bg-brand-gradient w-full rounded-xl py-3 font-semibold text-white disabled:opacity-60"
          >
            {busy ? "Please wait..." : "Create account"}
          </button>
        </form>

        <p className="mt-6 text-center text-sm text-ink/60">
          Already have an account?{" "}
          <Link href="/login" className="font-semibold text-brand">
            Login
          </Link>
        </p>
      </div>
    </div>
  );
}