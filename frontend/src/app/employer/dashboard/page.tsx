"use client";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useCallback, useEffect, useState } from "react";
import { API_URL } from "@/lib/api";
import { apiPost, useAuth } from "@/lib/auth";

type MyJob = {
  job_id: number;
  title: string;
  location: string | null;
  job_type: string | null;
  is_active: number;
  views_count: number;
  applications_count: number;
};

type Applicant = {
  application_id: number;
  seeker_id: number;
  resume_filename: string | null;
  app_status: string;
  applied_date: string;
  cover_letter: string | null;
  first_name: string;
  last_name: string;
  email: string | null;
  phone: string | null;
  city: string | null;
  skills: string | null;
  experience_years: number | null;
  education: string | null;
};

const STATUSES = ["Applied", "Shortlisted", "Interview", "Rejected", "Hired"];

const emptyJob = {
  title: "",
  description: "",
  requirements: "",
  location: "",
  salary_min: "",
  salary_max: "",
  job_type: "Full-time",
  category: "",
  skills_required: "",
  experience_required: "",
};

async function authGet<T>(path: string, token: string): Promise<T> {
  const res = await fetch(`${API_URL}${path}`, {
    headers: { Authorization: `Bearer ${token}` },
    cache: "no-store",
  });
  if (!res.ok) throw new Error(`Error ${res.status}`);
  return res.json();
}

export default function EmployerDashboard() {
  const router = useRouter();
  const { user, token, loading } = useAuth();
  const [tab, setTab] = useState<"jobs" | "post">("jobs");
  const [jobs, setJobs] = useState<MyJob[]>([]);
  const [openJob, setOpenJob] = useState<number | null>(null);
  const [applicants, setApplicants] = useState<Applicant[]>([]);
  const [form, setForm] = useState(emptyJob);
  const [msg, setMsg] = useState("");
  const [error, setError] = useState("");

  const loadJobs = useCallback(async () => {
    if (!token) return;
    try {
      const r = await authGet<{ jobs: MyJob[] }>("/api/employer/jobs", token);
      setJobs(r.jobs);
    } catch {
      setError("Could not load jobs.");
    }
  }, [token]);

  useEffect(() => {
    if (loading) return;
    if (!user) {
      router.replace("/login?next=/employer/dashboard");
      return;
    }
    if (user.role !== "employer") {
      router.replace("/dashboard");
      return;
    }
    // eslint-disable-next-line react-hooks/set-state-in-effect
    loadJobs();
  }, [loading, user, router, loadJobs]);

  async function viewApplicants(jobId: number) {
    if (!token) return;
    if (openJob === jobId) {
      setOpenJob(null);
      return;
    }
    const r = await authGet<{ applications: Applicant[] }>(
      `/api/employer/jobs/${jobId}/applications`,
      token
    );
    setApplicants(r.applications);
    setOpenJob(jobId);
  }

  async function downloadResume(seekerId: number, name: string | null) {
    if (!token) return;
    const res = await fetch(`${API_URL}/api/employer/resume/${seekerId}`, {
      headers: { Authorization: `Bearer ${token}` },
    });
    if (!res.ok) {
      alert("This applicant has not uploaded a resume.");
      return;
    }
    const blob = await res.blob();
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = name || "resume";
    a.click();
    URL.revokeObjectURL(url);
  }

  async function changeStatus(appId: number, status: string) {
    if (!token) return;
    await apiPost(`/api/employer/applications/${appId}/status`, { status }, token, "PUT");
    setApplicants((list) =>
      list.map((a) => (a.application_id === appId ? { ...a, app_status: status } : a))
    );
  }

  async function toggle(jobId: number) {
    if (!token) return;
    await apiPost(`/api/employer/jobs/${jobId}/toggle`, {}, token, "PUT");
    loadJobs();
  }

  async function remove(jobId: number) {
    if (!token) return;
    if (!confirm("This job and its applications will be deleted. Are you sure?")) return;
    await apiPost(`/api/employer/jobs/${jobId}`, {}, token, "DELETE");
    loadJobs();
  }

  async function postJob(e: React.FormEvent) {
    e.preventDefault();
    if (!token) return;
    setMsg("");
    setError("");
    try {
      await apiPost(
        "/api/employer/jobs",
        {
          ...form,
          salary_min: form.salary_min ? Number(form.salary_min) : null,
          salary_max: form.salary_max ? Number(form.salary_max) : null,
        },
        token
      );
      setMsg("Job posted ✔");
      setForm(emptyJob);
      loadJobs();
    } catch (err) {
      setError((err as Error).message);
    }
  }

  const f = (k: keyof typeof emptyJob, v: string) =>
    setForm((p) => ({ ...p, [k]: v }));

  if (loading || !user) return null;

  const input =
    "mt-1 w-full rounded-xl border border-ink/15 px-4 py-2.5 outline-none focus:border-brand";

  return (
    <div>
      <section className="bg-mist py-10">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-4">
          <div>
            <h1 className="text-3xl font-bold">
              Employer <span className="text-gradient">Dashboard</span>
            </h1>
            <p className="mt-1 text-ink/60">{user.name}</p>
          </div>
          <button
            onClick={() => {
              setTab("post");
              setMsg("");
              setError("");
            }}
            className="bg-brand-gradient rounded-full px-6 py-3 font-semibold text-white"
          >
            + Post a Job
          </button>
        </div>
      </section>

      <div className="mx-auto max-w-7xl px-4 py-8">
        <div className="flex gap-2 border-b border-ink/10">
          {(
            [
              ["jobs", `My Jobs (${jobs.length})`],
              ["post", "Post a Job"],
            ] as const
          ).map(([id, label]) => (
            <button
              key={id}
              onClick={() => {
                setTab(id);
                setMsg("");
                setError("");
              }}
              className={`-mb-px border-b-2 px-5 py-3 font-medium ${
                tab === id ? "border-brand text-brand" : "border-transparent text-ink/60"
              }`}
            >
              {label}
            </button>
          ))}
        </div>

        {error && <p className="mt-4 text-red-600">{error}</p>}

        {tab === "jobs" && (
          <div className="mt-6 space-y-4">
            {jobs.length === 0 && (
              <p className="text-ink/60">You have not posted any jobs yet.</p>
            )}
            {jobs.map((j) => (
              <div key={j.job_id} className="rounded-2xl border border-ink/10 p-5">
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <div>
                    <Link href={`/jobs/${j.job_id}`} className="text-lg font-semibold hover:text-brand">
                      {j.title}
                    </Link>
                    <p className="text-sm text-ink/60">
                      {j.location} • {j.job_type} • 👁 {j.views_count} • 📩{" "}
                      {j.applications_count} •{" "}
                      <span className={j.is_active ? "text-green-600" : "text-red-500"}>
                        {j.is_active ? "Open" : "Closed"}
                      </span>
                    </p>
                  </div>
                  <div className="flex gap-2 text-sm">
                    <button
                      onClick={() => viewApplicants(j.job_id)}
                      className="bg-brand-gradient rounded-full px-4 py-1.5 font-medium text-white"
                    >
                      {openJob === j.job_id ? "Hide" : "Applicants"}
                    </button>
                    <button
                      onClick={() => toggle(j.job_id)}
                      className="rounded-full border border-ink/15 px-4 py-1.5"
                    >
                      {j.is_active ? "Close" : "Reopen"}
                    </button>
                    <button
                      onClick={() => remove(j.job_id)}
                      className="rounded-full border border-red-300 px-4 py-1.5 text-red-500"
                    >
                      Delete
                    </button>
                  </div>
                </div>

                {openJob === j.job_id && (
                  <div className="mt-5 space-y-3 border-t border-ink/10 pt-5">
                    {applicants.length === 0 && (
                      <p className="text-sm text-ink/60">No applicants yet.</p>
                    )}
                    {applicants.map((a) => (
                      <div key={a.application_id} className="rounded-xl bg-mist p-4">
                        <div className="flex flex-wrap items-center justify-between gap-3">
                          <div>
                            <div className="font-semibold">
                              {a.first_name} {a.last_name}
                            </div>
                            <div className="text-sm text-ink/60">
                              {a.email} • {a.phone || "no phone"} • {a.city || ""}
                            </div>
                            <div className="mt-1 text-sm">
                              <b>Skills:</b> {a.skills || "-"} • <b>Exp:</b>{" "}
                              {a.experience_years ?? 0} yrs
                            </div>
                            {a.cover_letter && (
                              <p className="mt-2 text-sm italic text-ink/70">
                                “{a.cover_letter}”
                              </p>
                            )}
                            {a.resume_filename && (
                              <button
                                onClick={() => downloadResume(a.seeker_id, a.resume_filename)}
                                className="mt-2 rounded-full border border-brand px-4 py-1 text-sm font-medium text-brand hover:bg-brand hover:text-white"
                              >
                                ⬇ Download resume
                              </button>
                            )}
                          </div>
                          <select
                            value={a.app_status}
                            onChange={(e) => changeStatus(a.application_id, e.target.value)}
                            className="rounded-lg border border-ink/15 bg-white px-3 py-2"
                          >
                            {STATUSES.map((s) => (
                              <option key={s}>{s}</option>
                            ))}
                          </select>
                        </div>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            ))}
          </div>
        )}

        {tab === "post" && (
          <form onSubmit={postJob} className="mt-6 grid max-w-3xl gap-4 md:grid-cols-2">
            <label className="text-sm font-medium md:col-span-2">
              Job title
              <input required value={form.title} onChange={(e) => f("title", e.target.value)} className={input} />
            </label>
            <label className="text-sm font-medium md:col-span-2">
              Description
              <textarea required rows={4} value={form.description} onChange={(e) => f("description", e.target.value)} className={input} />
            </label>
            <label className="text-sm font-medium md:col-span-2">
              Requirements
              <textarea required rows={3} value={form.requirements} onChange={(e) => f("requirements", e.target.value)} className={input} />
            </label>
            <label className="text-sm font-medium">
              Location
              <input value={form.location} onChange={(e) => f("location", e.target.value)} className={input} />
            </label>
            <label className="text-sm font-medium">
              Category
              <input value={form.category} onChange={(e) => f("category", e.target.value)} placeholder="IT & Software" className={input} />
            </label>
            <label className="text-sm font-medium">
              Min salary
              <input type="number" value={form.salary_min} onChange={(e) => f("salary_min", e.target.value)} className={input} />
            </label>
            <label className="text-sm font-medium">
              Max salary
              <input type="number" value={form.salary_max} onChange={(e) => f("salary_max", e.target.value)} className={input} />
            </label>
            <label className="text-sm font-medium">
              Job type
              <select value={form.job_type} onChange={(e) => f("job_type", e.target.value)} className={input}>
                {["Full-time", "Part-time", "Remote", "Contract", "Internship"].map((t) => (
                  <option key={t}>{t}</option>
                ))}
              </select>
            </label>
            <label className="text-sm font-medium">
              Experience required
              <input value={form.experience_required} onChange={(e) => f("experience_required", e.target.value)} placeholder="2 years" className={input} />
            </label>
            <label className="text-sm font-medium md:col-span-2">
              Skills (comma separated)
              <input value={form.skills_required} onChange={(e) => f("skills_required", e.target.value)} className={input} />
            </label>
            <div className="flex items-center gap-4 md:col-span-2">
              <button className="bg-brand-gradient rounded-xl px-8 py-3 font-semibold text-white">
                Post job
              </button>
              {msg && <span className="font-medium text-green-600">{msg}</span>}
            </div>
          </form>
        )}
      </div>
    </div>
  );
}