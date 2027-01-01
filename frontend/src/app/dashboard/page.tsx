"use client";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { useCallback, useEffect, useState } from "react";
import RateBox from "@/components/RateBox";
import Stars from "@/components/Stars";
import { API_URL, formatSalary } from "@/lib/api";
import { apiPost, useAuth } from "@/lib/auth";

type Application = {
  application_id: number;
  app_status: string;
  applied_date: string;
  job_id: number;
  title: string;
  location: string | null;
  job_type: string | null;
  company_name: string;
};

type Saved = {
  job_id: number;
  title: string;
  location: string | null;
  job_type: string | null;
  salary_min: number | null;
  salary_max: number | null;
  company_name: string;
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
  interviewer_name: string | null;
  notes: string | null;
  title: string;
  company_name: string;
};

type Rateable = {
  application_id: number;
  title: string;
  company_name: string;
  my_rating: number | null;
};

type Profile = {
  first_name: string;
  last_name: string;
  email: string;
  phone: string | null;
  city: string | null;
  skills: string | null;
  experience_years: number | null;
  education: string | null;
  certifications: string | null;
  linkedin_url: string | null;
  github_url: string | null;
  portfolio_url: string | null;
  resume_filename: string | null;
};

type Tab = "apps" | "interviews" | "reviews" | "saved" | "profile";

const statusColor: Record<string, string> = {
  Applied: "bg-sky/30 text-cobalt",
  Shortlisted: "bg-lilac/40 text-violet",
  Interview: "bg-yellow-100 text-yellow-700",
  Rejected: "bg-red-100 text-red-600",
  Hired: "bg-green-100 text-green-700",
};

const interviewColor: Record<string, string> = {
  Scheduled: "bg-sky/30 text-cobalt",
  Completed: "bg-green-100 text-green-700",
  Cancelled: "bg-red-100 text-red-600",
};

async function authGet<T>(path: string, token: string): Promise<T> {
  const res = await fetch(`${API_URL}${path}`, {
    headers: { Authorization: `Bearer ${token}` },
    cache: "no-store",
  });
  if (!res.ok) throw new Error(`Error ${res.status}`);
  return res.json();
}

export default function SeekerDashboard() {
  const router = useRouter();
  const { user, token, loading } = useAuth();
  const [tab, setTab] = useState<Tab>("apps");
  const [apps, setApps] = useState<Application[]>([]);
  const [saved, setSaved] = useState<Saved[]>([]);
  const [interviews, setInterviews] = useState<Interview[]>([]);
  const [rateable, setRateable] = useState<Rateable[]>([]);
  const [profile, setProfile] = useState<Profile | null>(null);
  const [msg, setMsg] = useState("");
  const [error, setError] = useState("");

  const load = useCallback(async () => {
    if (!token) return;
    try {
      const [a, s, p, i, r] = await Promise.all([
        authGet<{ applications: Application[] }>("/api/me/applications", token),
        authGet<{ saved_jobs: Saved[] }>("/api/me/saved-jobs", token),
        authGet<Profile>("/api/me/profile", token),
        authGet<{ interviews: Interview[] }>("/api/me/interviews", token),
        authGet<{ items: Rateable[] }>("/api/me/rateable", token),
      ]);
      setApps(a.applications);
      setSaved(s.saved_jobs);
      setProfile(p);
      setInterviews(i.interviews);
      setRateable(r.items);
    } catch {
      setError("Could not load data. Please try again.");
    }
  }, [token]);

  useEffect(() => {
    if (loading) return;
    if (!user) {
      router.replace("/login?next=/dashboard");
      return;
    }
    if (user.role === "employer") {
      router.replace("/employer/dashboard");
      return;
    }
    if (user.role === "admin") {
      router.replace("/admin");
      return;
    }
    // eslint-disable-next-line react-hooks/set-state-in-effect
    load();
  }, [loading, user, router, load]);

  async function unsave(jobId: number) {
    if (!token) return;
    await apiPost(`/api/me/saved-jobs/${jobId}`, {}, token, "DELETE").catch(() => {});
    load();
  }

  async function saveProfile(e: React.FormEvent) {
    e.preventDefault();
    if (!token || !profile) return;
    setMsg("");
    setError("");
    try {
      await apiPost("/api/me/profile", profile, token, "PUT");
      setMsg("Profile saved ✔");
    } catch (err) {
      setError((err as Error).message);
    }
  }

  async function uploadResume(e: React.ChangeEvent<HTMLInputElement>) {
    const file = e.target.files?.[0];
    if (!file || !token) return;
    setMsg("");
    setError("");
    const fd = new FormData();
    fd.append("file", file);
    try {
      const res = await fetch(`${API_URL}/api/me/resume`, {
        method: "POST",
        headers: { Authorization: `Bearer ${token}` },
        body: fd,
      });
      const data = await res.json().catch(() => ({}));
      if (res.ok) {
        setMsg("Resume uploaded ✔");
        load();
      } else {
        setError(typeof data.detail === "string" ? data.detail : "Upload failed");
      }
    } catch {
      setError("Upload failed. Please try again.");
    }
  }

  async function rateCompany(appId: number, rating: number, review: string) {
    await apiPost(
      `/api/me/applications/${appId}/rate`,
      { rating, review },
      token
    );
    await load();
  }

  const set = (k: keyof Profile, v: string) =>
    setProfile((p) => (p ? { ...p, [k]: v } : p));

  if (loading || !user) return null;

  const upcomingCount = interviews.filter(
    (i) =>
      i.interview_status === "Scheduled" &&
      new Date(`${i.scheduled_date}T${i.scheduled_time}`) > new Date()
  ).length;
  const toRate = rateable.filter((r) => r.my_rating == null).length;

  const tabs: { id: Tab; label: string }[] = [
    { id: "apps", label: `My Applications (${apps.length})` },
    { id: "interviews", label: `Interviews (${upcomingCount})` },
    { id: "reviews", label: `Reviews${toRate ? ` (${toRate})` : ""}` },
    { id: "saved", label: `Saved Jobs (${saved.length})` },
    { id: "profile", label: "Profile" },
  ];

  return (
    <div>
      <section className="bg-mist py-10">
        <div className="mx-auto max-w-7xl px-4">
          <h1 className="text-3xl font-bold">
            Welcome, <span className="text-gradient">{user.name.split(" ")[0]}</span>
          </h1>
          <p className="mt-1 text-ink/60">Manage your applications and profile here</p>
        </div>
      </section>

      <div className="mx-auto max-w-7xl px-4 py-8">
        <div className="flex flex-wrap gap-2 border-b border-ink/10">
          {tabs.map((t) => (
            <button
              key={t.id}
              onClick={() => {
                setTab(t.id);
                setMsg("");
                setError("");
              }}
              className={`-mb-px border-b-2 px-5 py-3 font-medium ${
                tab === t.id ? "border-brand text-brand" : "border-transparent text-ink/60"
              }`}
            >
              {t.label}
            </button>
          ))}
        </div>

        {error && <p className="mt-4 text-red-600">{error}</p>}

        {tab === "apps" && (
          <div className="mt-6 space-y-4">
            {apps.length === 0 && (
              <p className="text-ink/60">
                You have not applied to any jobs yet.{" "}
                <Link href="/jobs" className="text-brand">Browse jobs</Link>
              </p>
            )}
            {apps.map((a) => (
              <div
                key={a.application_id}
                className="flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-ink/10 p-5"
              >
                <div>
                  <Link href={`/jobs/${a.job_id}`} className="text-lg font-semibold hover:text-brand">
                    {a.title}
                  </Link>
                  <p className="text-sm text-ink/60">
                    {a.company_name} • {a.location} • Applied{" "}
                    {new Date(a.applied_date).toLocaleDateString()}
                  </p>
                </div>
                <span
                  className={`rounded-full px-4 py-1 text-sm font-semibold ${
                    statusColor[a.app_status] || "bg-mist"
                  }`}
                >
                  {a.app_status}
                </span>
              </div>
            ))}
          </div>
        )}

        {tab === "interviews" && (
          <div className="mt-6 space-y-4">
            {interviews.length === 0 && (
              <p className="text-ink/60">
                No interviews yet. Employers will schedule them after reviewing your application.
              </p>
            )}
            {interviews.map((i) => {
              const past =
                new Date(`${i.scheduled_date}T${i.scheduled_time}`) < new Date();
              return (
                <div
                  key={i.interview_id}
                  className={`rounded-2xl border border-ink/10 p-5 ${
                    past || i.interview_status !== "Scheduled" ? "opacity-70" : ""
                  }`}
                >
                  <div className="flex flex-wrap items-center justify-between gap-3">
                    <div>
                      <div className="text-lg font-semibold">
                        {i.title} • {i.company_name}
                      </div>
                      <p className="mt-1 text-sm text-ink/60">
                        📅 {i.scheduled_date} at {i.scheduled_time} • {i.duration_minutes} min •{" "}
                        {i.interview_type}
                        {past && i.interview_status === "Scheduled" ? " • Past" : ""}
                      </p>
                      {i.interview_location && (
                        <p className="text-sm text-ink/60">📍 {i.interview_location}</p>
                      )}
                      {i.interviewer_name && (
                        <p className="text-sm text-ink/60">Interviewer: {i.interviewer_name}</p>
                      )}
                      {i.notes && (
                        <p className="mt-1 text-sm italic text-ink/70">“{i.notes}”</p>
                      )}
                    </div>
                    <div className="flex items-center gap-3">
                      {i.meeting_link && i.interview_status === "Scheduled" && !past && (
                        <a
                          href={i.meeting_link}
                          target="_blank"
                          rel="noreferrer"
                          className="bg-brand-gradient rounded-full px-5 py-1.5 text-sm font-semibold text-white"
                        >
                          Join
                        </a>
                      )}
                      <span
                        className={`rounded-full px-4 py-1 text-sm font-semibold ${
                          interviewColor[i.interview_status] || "bg-mist"
                        }`}
                      >
                        {i.interview_status}
                      </span>
                    </div>
                  </div>
                </div>
              );
            })}
          </div>
        )}

        {tab === "reviews" && (
          <div className="mt-6 space-y-4">
            {rateable.length === 0 && (
              <p className="text-ink/60">
                You can rate a company after you complete an interview or get hired.
              </p>
            )}
            {rateable.map((r) => (
              <div key={r.application_id} className="rounded-2xl border border-ink/10 p-5">
                <div className="flex flex-wrap items-center justify-between gap-3">
                  <div>
                    <div className="text-lg font-semibold">{r.company_name}</div>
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
                      rateCompany(r.application_id, rating, review)
                    }
                  />
                )}
              </div>
            ))}
          </div>
        )}

        {tab === "saved" && (
          <div className="mt-6 space-y-4">
            {saved.length === 0 && <p className="text-ink/60">No saved jobs.</p>}
            {saved.map((s) => (
              <div
                key={s.job_id}
                className="flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-ink/10 p-5"
              >
                <div>
                  <Link href={`/jobs/${s.job_id}`} className="text-lg font-semibold hover:text-brand">
                    {s.title}
                  </Link>
                  <p className="text-sm text-ink/60">
                    {s.company_name} • {s.location} • {formatSalary(s.salary_min, s.salary_max)}
                  </p>
                </div>
                <button
                  onClick={() => unsave(s.job_id)}
                  className="rounded-full border border-ink/15 px-4 py-1.5 text-sm hover:border-red-400 hover:text-red-500"
                >
                  Remove
                </button>
              </div>
            ))}
          </div>
        )}

        {tab === "profile" && profile && (
          <form onSubmit={saveProfile} className="mt-6 grid max-w-3xl gap-4 md:grid-cols-2">
            {(
              [
                ["first_name", "First name"],
                ["last_name", "Last name"],
                ["phone", "Phone"],
                ["city", "City"],
                ["education", "Education"],
                ["experience_years", "Experience (years)"],
                ["linkedin_url", "LinkedIn URL"],
                ["github_url", "GitHub URL"],
                ["portfolio_url", "Portfolio URL"],
              ] as [keyof Profile, string][]
            ).map(([k, label]) => (
              <label key={k} className="block text-sm font-medium">
                {label}
                <input
                  value={(profile[k] as string | number | null) ?? ""}
                  onChange={(e) => set(k, e.target.value)}
                  className="mt-1 w-full rounded-xl border border-ink/15 px-4 py-2.5 outline-none focus:border-brand"
                />
              </label>
            ))}
            <label className="block text-sm font-medium md:col-span-2">
              Skills (comma separated)
              <textarea
                rows={2}
                value={profile.skills ?? ""}
                onChange={(e) => set("skills", e.target.value)}
                className="mt-1 w-full rounded-xl border border-ink/15 px-4 py-2.5 outline-none focus:border-brand"
              />
            </label>
            <label className="block text-sm font-medium md:col-span-2">
              Certifications
              <textarea
                rows={2}
                value={profile.certifications ?? ""}
                onChange={(e) => set("certifications", e.target.value)}
                className="mt-1 w-full rounded-xl border border-ink/15 px-4 py-2.5 outline-none focus:border-brand"
              />
            </label>

            <div className="rounded-xl border border-dashed border-ink/20 p-5 md:col-span-2">
              <div className="text-sm font-medium">Resume (PDF or DOCX, max 5 MB)</div>
              <p className="mt-1 text-sm text-ink/60">
                {profile.resume_filename
                  ? `Current: ${profile.resume_filename}`
                  : "No resume uploaded yet."}
              </p>
              <input
                type="file"
                accept=".pdf,.docx"
                onChange={uploadResume}
                className="mt-3 text-sm"
              />
            </div>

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