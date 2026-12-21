"use client";
import Link from "next/link";
import { useRouter, useSearchParams } from "next/navigation";
import { Suspense, useState } from "react";
import { apiPost, useAuth, User } from "@/lib/auth";
import GoogleButton from "@/components/GoogleButton";

function LoginForm() {
  const router = useRouter();
  const params = useSearchParams();
  const next = params.get("next") || "";
  const { login } = useAuth();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  async function submit(e: React.FormEvent) {
    e.preventDefault();
    setError("");
    setBusy(true);
    try {
      const data = await apiPost<{ token: string; user: User }>(
        "/api/auth/login",
        { email, password }
      );
      login(data.token, data.user);
      router.push(
        next || (data.user.role === "employer" ? "/employer/dashboard" : "/dashboard")
      );
    } catch (err) {
      const m = (err as Error).message;
      setError(m === "Failed to fetch" ? "Could not connect to the server. Please try again." : m);
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="mx-auto max-w-md px-4 py-16">
      <div className="rounded-3xl border border-ink/10 bg-white p-8 shadow-xl shadow-brand/5">
        <h1 className="text-3xl font-bold">
          Welcome <span className="text-gradient">back</span>
        </h1>
        <p className="mt-2 text-ink/60">Login to continue</p>

        <div className="mt-6">
          <GoogleButton label="Continue with Google" />
        </div>

        <div className="my-6 flex items-center gap-3 text-sm text-ink/40">
          <div className="h-px flex-1 bg-ink/10" /> or <div className="h-px flex-1 bg-ink/10" />
        </div>

        <form onSubmit={submit} className="space-y-4">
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
            placeholder="Password"
            className="w-full rounded-xl border border-ink/15 px-4 py-3 outline-none focus:border-brand"
          />
          {error && <p className="text-sm text-red-600">{error}</p>}
          <button
            disabled={busy}
            className="bg-brand-gradient w-full rounded-xl py-3 font-semibold text-white disabled:opacity-60"
          >
            {busy ? "Please wait..." : "Login"}
          </button>
        </form>

        <p className="mt-6 text-center text-sm text-ink/60">
          Don&apos;t have an account?{" "}
          <Link href="/signup" className="font-semibold text-brand">
            Sign up
          </Link>
        </p>
      </div>
    </div>
  );
}

export default function LoginPage() {
  return (
    <Suspense>
      <LoginForm />
    </Suspense>
  );
}