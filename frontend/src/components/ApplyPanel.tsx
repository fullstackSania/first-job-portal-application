"use client";
import Link from "next/link";
import { useState } from "react";
import { apiPost, useAuth } from "@/lib/auth";

export default function ApplyPanel({ jobId }: { jobId: number }) {
  const { user, token, loading } = useAuth();
  const [cover, setCover] = useState("");
  const [msg, setMsg] = useState("");
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(false);

  if (loading) return null;

  if (!user) {
    return (
      <div className="mt-5 space-y-3">
        <Link
          href={`/login?next=/jobs/${jobId}`}
          className="bg-brand-gradient block rounded-xl py-3 text-center font-semibold text-white"
        >
          Login to apply
        </Link>
        <Link href="/signup" className="block text-center text-sm text-brand">
          Naya account banao
        </Link>
      </div>
    );
  }

  if (user.role !== "seeker") {
    return (
      <p className="mt-5 text-sm text-ink/60">
        Sirf job seekers apply kar sakte hain.
      </p>
    );
  }

  async function apply() {
    setError("");
    setMsg("");
    setBusy(true);
    try {
      await apiPost(`/api/me/jobs/${jobId}/apply`, { cover_letter: cover }, token);
      setMsg("Application submit ho gayi! 🎉");
    } catch (e) {
      setError((e as Error).message);
    } finally {
      setBusy(false);
    }
  }

  async function save() {
    setError("");
    setMsg("");
    try {
      await apiPost(`/api/me/saved-jobs/${jobId}`, {}, token);
      setMsg("Job saved ✔");
    } catch (e) {
      setError((e as Error).message);
    }
  }

  return (
    <div className="mt-5 space-y-3">
      <textarea
        value={cover}
        onChange={(e) => setCover(e.target.value)}
        rows={4}
        placeholder="Cover letter (optional)"
        className="w-full rounded-xl border border-ink/15 px-4 py-3 outline-none focus:border-brand"
      />
      <button
        onClick={apply}
        disabled={busy}
        className="bg-brand-gradient w-full rounded-xl py-3 font-semibold text-white disabled:opacity-60"
      >
        {busy ? "Submitting..." : "Apply now"}
      </button>
      <button
        onClick={save}
        className="w-full rounded-xl border border-ink/15 py-3 font-medium hover:border-brand hover:text-brand"
      >
        Save job
      </button>
      {msg && <p className="text-sm text-green-600">{msg}</p>}
      {error && <p className="text-sm text-red-600">{error}</p>}
    </div>
  );
}