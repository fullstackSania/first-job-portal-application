"use client";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useCallback, useEffect, useState } from "react";
import RateBox from "@/components/RateBox";
import Stars from "@/components/Stars";
import { API_URL, logoUrl } from "@/lib/api";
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

type Company = {
  company_name: string;
  industry: string | null;
  location: string | null;
  contact_phone: string | null;
  company_description: string | null;
  website_url: string | null;
  company_size: string | null;
  founded_year: number | null;
  linkedin_url: string | null;
  logo_path: string | null;
};

type Interview = {
  interview_id: number;
  scheduled_date: string;
  scheduled_time: string;
  duration_minutes: number;
  interview_type: string;
  meeting_link: string | null;
  interview_location: string | null;
  interview_status: string;
  result: string | null;
  title: string;
  first_name: string;
  last_name: string;
};

type Rateable = {
  application_id: number;
  title: string;
  first_name: string;
  last_name: string;
  my_rating: number | null;
};

type Tab = "jobs" | "post" | "interviews" | "ratings" | "company";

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
  education_required: "",
  closing_date: "",
};

const emptySched = {
  scheduled_date: "",
  scheduled_time: "",
  duration_minutes: "60",
  interview_type: "Online",
  meeting_link: "",
  interview_location: "",
  interviewer_name: "",
  notes: "",
};

const pad = (n: number) => String(n).padStart(2, "0");

const fullName = (first: string, last: string) =>
  `${first} ${last && last !== "-" ? last : ""}`.trim();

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
  const [tab, setTab] = useState<Tab>("jobs");
  const [jobs, setJobs] = useState<MyJob[]>([]);
  const [openJob, setOpenJob] = useState<number | null>(null);
  const [applicants, setApplicants] = useState<Applicant[]>([]);
  const [form, setForm] = useState(emptyJob);
  const [editingId, setEditingId] = useState<number | null>(null);
  const [company, setCompany] = useState<Company | null>(null);
  const [interviews, setInterviews] = useState<Interview[]>([]);
  const [rateable, setRateable] = useState<Rateable[]>([]);
  const [schedFor, setSchedFor] = useState<number | null>(null);
  const [sched, setSched] = useState(emptySched);
  const [schedMsg, setSchedMsg] = useState("");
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

  const loadCompany = useCallback(async () => {
    if (!token) return;
    try {
      setCompany(await authGet<Company>("/api/employer/profile", token));
    } catch {
      setError("Could not load company profile.");
    }
  }, [token]);

  const loadInterviews = useCallback(async () => {
    if (!token) return;
    try {
      const r = await authGet<{ interviews: Interview[] }>(
        "/api/employer/interviews",
        token
      );
      setInterviews(r.interviews);
    } catch {
      setError("Could not load interviews.");
    }
  }, [token]);

  const loadRateable = useCallback(async () => {
    if (!token) return;
    try {
      const r = await authGet<{ items: Rateable[] }>("/api/employer/rateable", token);
      setRateable(r.items);
    } catch {
      setError("Could not load ratings.");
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
    loadCompany();
    loadInterviews();
    loadRateable();
  }, [loading, user, router, loadJobs, loadCompany, loadInterviews, loadRateable]);

  function switchTab(t: Tab) {
    setTab(t);
    setMsg("");
    setError("");
    if (t !== "post") {
      setEditingId(null);
      setForm(emptyJob);
    }
  }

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
    setSchedFor(null);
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
    loadRateable();
  }

  async function scheduleInterview(e: React.FormEvent) {
    e.preventDefault();
    if (!token || !schedFor) return;
    setSchedMsg("");

    const when = new Date(`${sched.scheduled_date}T${sched.scheduled_time}`);
    if (isNaN(when.getTime()) || when <= new Date()) {
      setSchedMsg("Please choose a future date and time.");
      return;
    }
    const duration = Number(sched.duration_minutes) || 60;
    if (duration < 15 || duration > 240) {
      setSchedMsg("Duration must be between 15 and 240 minutes.");
      return;
    }

    try {
      await apiPost(
        `/api/employer/applications/${schedFor}/interview`,
        {
          ...sched,
          duration_minutes: duration,
          meeting_link: sched.meeting_link || null,
          interview_location: sched.interview_location || null,
          interviewer_name: sched.interviewer_name || null,
          notes: sched.notes || null,
        },
        token
      );
      setApplicants((list) =>
        list.map((a) =>
          a.application_id === schedFor ? { ...a, app_status: "Interview" } : a
        )
      );
      setSchedFor(null);
      setSched(emptySched);
      setMsg("Interview scheduled ✔ The candidate has been notified.");
      loadInterviews();
    } catch (err) {
      setSchedMsg((err as Error).message);
    }
  }

  async function updateInterview(id: number, status: string, result?: string) {
    if (!token) return;
    setError("");
    try {
      await apiPost(
        `/api/employer/interviews/${id}/status`,
        { status, result: result ?? null },
        token,
        "PUT"
      );
      loadInterviews();
      loadRateable();
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function rateCandidate(appId: number, rating: number, review: string) {
    await apiPost(
      `/api/employer/applications/${appId}/rate`,
      { rating, review },
      token
    );
    await loadRateable();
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

  async function startEdit(jobId: number) {
    if (!token) return;
    setMsg("");
    setError("");
    try {
      const j = await authGet<Record<string, string | number | null>>(
        `/api/employer/jobs/${jobId}`,
        token
      );
      setForm({
        title: String(j.title ?? ""),
        description: String(j.description ?? ""),
        requirements: String(j.requirements ?? ""),
        location: String(j.location ?? ""),
        salary_min: j.salary_min != null ? String(j.salary_min) : "",
        salary_max: j.salary_max != null ? String(j.salary_max) : "",
        job_type: String(j.job_type ?? "Full-time"),
        category: String(j.category ?? ""),
        skills_required: String(j.skills_required ?? ""),
        experience_required: String(j.experience_required ?? ""),
        education_required: String(j.education_required ?? ""),
        closing_date: String(j.closing_date ?? ""),
      });
      setEditingId(jobId);
      setTab("post");
    } catch {
      setError("Could not load job details.");
    }
  }

  async function submitJob(e: React.FormEvent) {
    e.preventDefault();
    if (!token) return;
    setMsg("");
    setError("");
    const body = {
      ...form,
      salary_min: form.salary_min ? Number(form.salary_min) : null,
      salary_max: form.salary_max ? Number(form.salary_max) : null,
      closing_date: form.closing_date || null,
    };
    try {
      if (editingId) {
        await apiPost(`/api/employer/jobs/${editingId}`, body, token, "PUT");
        setMsg("Job updated ✔");
      } else {
        await apiPost("/api/employer/jobs", body, token);
        setMsg("Job posted ✔");
        setForm(emptyJob);
      }
      loadJobs();
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function saveCompany(e: React.FormEvent) {
    e.preventDefault();
    if (!token || !company) return;
    setMsg("");
    setError("");
    try {
      await apiPost(
        "/api/employer/profile",
        {
          ...company,
          founded_year: company.founded_year ? Number(company.founded_year) : null,
        },
        token,
        "PUT"
      );
      setMsg("Company profile saved ✔");
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function uploadLogo(e: React.ChangeEvent<HTMLInputElement>) {
    const file = e.target.files?.[0];
    if (!file || !token) return;
    setMsg("");
    setError("");
    const fd = new FormData();
    fd.append("file", file);
    try {
      const res = await fetch(`${API_URL}/api/employer/logo`, {
        method: "POST",
        headers: { Authorization: `Bearer ${token}` },
        body: fd,
      });
      const data = await res.json().catch(() => ({}));
      if (res.ok) {
        setMsg("Logo uploaded ✔");
        loadCompany();
      } else {
        setError(typeof data.detail === "string" ? data.detail : "Upload failed");
      }
    } catch {
      setError("Upload failed. Please try again.");
    }
  }

  const f = (k: keyof typeof emptyJob, v: string) =>
    setForm((p) => ({ ...p, [k]: v }));
  const c = (k: keyof Company, v: string) =>
    setCompany((p) => (p ? { ...p, [k]: v } : p));
  const s = (k: keyof typeof emptySched, v: string) =>
    setSched((p) => ({ ...p, [k]: v }));

  if (loading || !user) return null;

  const input =
    "mt-1 w-full rounded-xl border border-ink/15 px-4 py-2.5 outline-none focus:border-brand";
  const logo = logoUrl(company?.logo_path);
  const interviewColor: Record<string, string> = {
    Scheduled: "bg-sky/30 text-cobalt",
    Completed: "bg-green-100 text-green-700",
    Cancelled: "bg-red-100 text-red-600",
  };

  const now = new Date();
  const todayStr = `${now.getFullYear()}-${pad(now.getMonth() + 1)}-${pad(now.getDate())}`;
  const nowTime = `${pad(now.getHours())}:${pad(now.getMinutes())}`;
  const toRate = rateable.filter((r) => r.my_rating == null).length;

  return (
    <div>
      <section className="bg-mist py-10">
        <div className="mx-auto flex max-w-7xl items-center justify-between px-4">
          <div>
            <h1 className="text-3xl font-bold">
              Employer <span className="text-gradient">Dashboard</span>
            </h1>
            <p className="mt-1 text-ink/60">{company?.company_name || user.name}</p>
          </div>
          <button
            onClick={() => {
              setEditingId(null);
              setForm(emptyJob);
              switchTab("post");
            }}
            className="bg-brand-gradient rounded-full px-6 py-3 font-semibold text-white"
          >
            + Post a Job
          </button>
        </div>
      </section>

      <div className="mx-auto max-w-7xl px-4 py-8">
        <div className="flex flex-wrap gap-2 border-b border-ink/10">
          {(
            [
              ["jobs", `My Jobs (${jobs.length})`],
              ["post", editingId ? "Edit Job" : "Post a Job"],
              ["interviews", `Interviews (${interviews.length})`],
              ["ratings", `Ratings${toRate ? ` (${toRate})` : ""}`],
              ["company", "Company Profile"],
            ] as [Tab, string][]
          ).map(([id, label]) => (
            <button
              key={id}
              onClick={() => switchTab(id)}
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
            {msg && <p className="text-green-600">{msg}</p>}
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
                  <div className="flex flex-wrap gap-2 text-sm">
                    <button
                      onClick={() => viewApplicants(j.job_id)}
                      className="bg-brand-gradient rounded-full px-4 py-1.5 font-medium text-white"
                    >
                      {openJob === j.job_id ? "Hide" : "Applicants"}
                    </button>
                    <button
                      onClick={() => startEdit(j.job_id)}
                      className="rounded-full border border-brand px-4 py-1.5 text-brand"
                    >
                      Edit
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
                              {fullName(a.first_name, a.last_name)}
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
                            <div className="mt-2 flex flex-wrap gap-2">
                              {a.resume_filename && (
                                <button
                                  onClick={() => downloadResume(a.seeker_id, a.resume_filename)}
                                  className="rounded-full border border-brand px-4 py-1 text-sm font-medium text-brand hover:bg-brand hover:text-white"
                                >
                                  ⬇ Download resume
                                </button>
                              )}
                              <button
                                onClick={() => {
                                  setSchedFor(schedFor === a.application_id ? null : a.application_id);
                                  setSchedMsg("");
                                }}
                                className="rounded-full border border-violet px-4 py-1 text-sm font-medium text-violet hover:bg-violet hover:text-white"
                              >
                                📅 Schedule interview
                              </button>
                            </div>
                          </div>
                          <select
                            value={a.app_status}
                            onChange={(e) => changeStatus(a.application_id, e.target.value)}
                            className="rounded-lg border border-ink/15 bg-white px-3 py-2"
                          >
                            {STATUSES.map((st) => (
                              <option key={st}>{st}</option>
                            ))}
                          </select>
                        </div>

                        {schedFor === a.application_id && (
                          <form
                            onSubmit={scheduleInterview}
                            className="mt-4 grid gap-3 rounded-xl bg-white p-4 md:grid-cols-2"
                          >
                            <label className="text-sm font-medium">
                              Date
                              <input
                                required
                                type="date"
                                min={todayStr}
                                value={sched.scheduled_date}
                                onChange={(e) => s("scheduled_date", e.target.value)}
                                className={input}
                              />
                            </label>
                            <label className="text-sm font-medium">
                              Time
                              <input
                                required
                                type="time"
                                min={sched.scheduled_date === todayStr ? nowTime : undefined}
                                value={sched.scheduled_time}
                                onChange={(e) => s("scheduled_time", e.target.value)}
                                className={input}
                              />
                            </label>
                            <label className="text-sm font-medium">
                              Type
                              <select value={sched.interview_type} onChange={(e) => s("interview_type", e.target.value)} className={input}>
                                {["Online", "On-site", "Phone"].map((t) => (
                                  <option key={t}>{t}</option>
                                ))}
                              </select>
                            </label>
                            <label className="text-sm font-medium">
                              Duration (minutes)
                              <input
                                type="number"
                                min={15}
                                max={240}
                                value={sched.duration_minutes}
                                onChange={(e) => s("duration_minutes", e.target.value)}
                                className={input}
                              />
                            </label>
                            {sched.interview_type === "Online" ? (
                              <label className="text-sm font-medium md:col-span-2">
                                Meeting link
                                <input
                                  required
                                  value={sched.meeting_link}
                                  onChange={(e) => s("meeting_link", e.target.value)}
                                  placeholder="https://meet.google.com/..."
                                  className={input}
                                />
                              </label>
                            ) : sched.interview_type === "On-site" ? (
                              <label className="text-sm font-medium md:col-span-2">
                                Location
                                <input
                                  required
                                  value={sched.interview_location}
                                  onChange={(e) => s("interview_location", e.target.value)}
                                  className={input}
                                />
                              </label>
                            ) : null}
                            <label className="text-sm font-medium">
                              Interviewer name
                              <input value={sched.interviewer_name} onChange={(e) => s("interviewer_name", e.target.value)} className={input} />
                            </label>
                            <label className="text-sm font-medium">
                              Notes
                              <input value={sched.notes} onChange={(e) => s("notes", e.target.value)} className={input} />
                            </label>
                            <div className="flex items-center gap-4 md:col-span-2">
                              <button className="bg-brand-gradient rounded-xl px-6 py-2.5 font-semibold text-white">
                                Schedule
                              </button>
                              {schedMsg && <span className="text-sm text-red-600">{schedMsg}</span>}
                            </div>
                          </form>
                        )}
                      </div>
                    ))}
                  </div>
                )}
              </div>
            ))}
          </div>
        )}

        {tab === "post" && (
          <form onSubmit={submitJob} className="mt-6 grid max-w-3xl gap-4 md:grid-cols-2">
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
            <label className="text-sm font-medium">
              Education required
              <input value={form.education_required} onChange={(e) => f("education_required", e.target.value)} placeholder="Bachelor's" className={input} />
            </label>
            <label className="text-sm font-medium">
              Closing date
              <input type="date" min={todayStr} value={form.closing_date} onChange={(e) => f("closing_date", e.target.value)} className={input} />
            </label>
            <label className="text-sm font-medium md:col-span-2">
              Skills (comma separated)
              <input value={form.skills_required} onChange={(e) => f("skills_required", e.target.value)} className={input} />
            </label>
            <div className="flex items-center gap-4 md:col-span-2">
              <button className="bg-brand-gradient rounded-xl px-8 py-3 font-semibold text-white">
                {editingId ? "Save changes" : "Post job"}
              </button>
              {editingId && (
                <button
                  type="button"
                  onClick={() => switchTab("jobs")}
                  className="rounded-xl border border-ink/15 px-6 py-3"
                >
                  Cancel
                </button>
              )}
              {msg && <span className="font-medium text-green-600">{msg}</span>}
            </div>
          </form>
        )}

        {tab === "interviews" && (
          <div className="mt-6 space-y-4">
            {interviews.length === 0 && (
              <p className="text-ink/60">
                No interviews yet. Open a job&apos;s applicants and click Schedule interview.
              </p>
            )}
            {interviews.map((i) => (
              <div key={i.interview_id} className="rounded-2xl border border-ink/10 p-5">
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <div>
                    <div className="text-lg font-semibold">
                      {fullName(i.first_name, i.last_name)} • {i.title}
                    </div>
                    <p className="text-sm text-ink/60">
                      📅 {i.scheduled_date} at {i.scheduled_time} • {i.duration_minutes} min •{" "}
                      {i.interview_type}
                      {i.meeting_link ? ` • ${i.meeting_link}` : ""}
                      {i.interview_location ? ` • ${i.interview_location}` : ""}
                    </p>
                    {i.interview_status === "Completed" && (
                      <p className="mt-1 text-sm">Result: <b>{i.result}</b></p>
                    )}
                  </div>
                  <span
                    className={`rounded-full px-4 py-1 text-sm font-semibold ${
                      interviewColor[i.interview_status] || "bg-mist"
                    }`}
                  >
                    {i.interview_status}
                  </span>
                </div>
                {i.interview_status === "Scheduled" && (
                  <div className="mt-4 flex flex-wrap gap-2 text-sm">
                    <button
                      onClick={() => updateInterview(i.interview_id, "Completed", "Passed")}
                      className="rounded-full border border-green-400 px-4 py-1.5 text-green-700"
                    >
                      Completed: Passed
                    </button>
                    <button
                      onClick={() => updateInterview(i.interview_id, "Completed", "Failed")}
                      className="rounded-full border border-ink/20 px-4 py-1.5"
                    >
                      Completed: Failed
                    </button>
                    <button
                      onClick={() => updateInterview(i.interview_id, "Cancelled")}
                      className="rounded-full border border-red-300 px-4 py-1.5 text-red-500"
                    >
                      Cancel interview
                    </button>
                  </div>
                )}
              </div>
            ))}
          </div>
        )}

        {tab === "ratings" && (
          <div className="mt-6 space-y-4">
            {rateable.length === 0 && (
              <p className="text-ink/60">
                You can rate a candidate after completing an interview or hiring them.
              </p>
            )}
            {rateable.map((r) => (
              <div key={r.application_id} className="rounded-2xl border border-ink/10 p-5">
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <div>
                    <div className="text-lg font-semibold">
                      {fullName(r.first_name, r.last_name)}
                    </div>
                    <p className="text-sm text-ink/60">{r.title}</p>
                  </div>
                  {r.my_rating != null && (
                    <div className="text-sm text-ink/60">
                      You rated: <Stars value={r.my_rating} />
                    </div>
                  )}
                </div>
                {r.my_rating == null && (
                  <RateBox
                    onSubmit={(rating, review) =>
                      rateCandidate(r.application_id, rating, review)
                    }
                  />
                )}
              </div>
            ))}
          </div>
        )}

        {tab === "company" && company && (
          <form onSubmit={saveCompany} className="mt-6 grid max-w-3xl gap-4 md:grid-cols-2">
            <div className="flex items-center gap-5 rounded-xl border border-dashed border-ink/20 p-5 md:col-span-2">
              {logo ? (
                // eslint-disable-next-line @next/next/no-img-element
                <img src={logo} alt="Logo" className="h-20 w-20 rounded-xl object-cover" />
              ) : (
                <div className="bg-brand-gradient flex h-20 w-20 items-center justify-center rounded-xl text-3xl font-bold text-white">
                  {company.company_name.charAt(0).toUpperCase()}
                </div>
              )}
              <div>
                <div className="text-sm font-medium">Company logo (PNG, JPG or WEBP, max 2 MB)</div>
                <input
                  type="file"
                  accept=".png,.jpg,.jpeg,.webp"
                  onChange={uploadLogo}
                  className="mt-2 text-sm"
                />
              </div>
            </div>

            <label className="text-sm font-medium md:col-span-2">
              Company name
              <input required value={company.company_name} onChange={(e) => c("company_name", e.target.value)} className={input} />
            </label>
            <label className="text-sm font-medium">
              Industry
              <input value={company.industry ?? ""} onChange={(e) => c("industry", e.target.value)} className={input} />
            </label>
            <label className="text-sm font-medium">
              Location
              <input value={company.location ?? ""} onChange={(e) => c("location", e.target.value)} className={input} />
            </label>
            <label className="text-sm font-medium">
              Contact phone
              <input value={company.contact_phone ?? ""} onChange={(e) => c("contact_phone", e.target.value)} className={input} />
            </label>
            <label className="text-sm font-medium">
              Company size
              <input value={company.company_size ?? ""} onChange={(e) => c("company_size", e.target.value)} placeholder="11-50" className={input} />
            </label>
            <label className="text-sm font-medium">
              Founded year
              <input type="number" value={company.founded_year ?? ""} onChange={(e) => c("founded_year", e.target.value)} className={input} />
            </label>
            <label className="text-sm font-medium">
              Website
              <input value={company.website_url ?? ""} onChange={(e) => c("website_url", e.target.value)} className={input} />
            </label>
            <label className="text-sm font-medium md:col-span-2">
              LinkedIn URL
              <input value={company.linkedin_url ?? ""} onChange={(e) => c("linkedin_url", e.target.value)} className={input} />
            </label>
            <label className="text-sm font-medium md:col-span-2">
              Company description
              <textarea rows={4} value={company.company_description ?? ""} onChange={(e) => c("company_description", e.target.value)} className={input} />
            </label>
            <div className="flex items-center gap-4 md:col-span-2">
              <button className="bg-brand-gradient rounded-xl px-8 py-3 font-semibold text-white">
                Save profile
              </button>
              {msg && <span className="font-medium text-green-600">{msg}</span>}
            </div>
          </form>
        )}
      </div>
    </div>
  );
}