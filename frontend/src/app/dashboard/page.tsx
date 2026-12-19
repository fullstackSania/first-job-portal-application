
"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import {
  useCallback,
  useEffect,
  useState,
  type ChangeEvent,
  type FormEvent,
} from "react";

import { API_URL, formatSalary } from "@/lib/api";
import { apiPost, useAuth } from "@/lib/auth";

// Application Type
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

// Saved Jobs Type
type Saved = {
  job_id: number;
  title: string;
  location: string | null;
  job_type: string | null;
  salary_min: number | null;
  salary_max: number | null;
  company_name: string;
};

// Profile Type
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

// Application Status Colors
const statusColor: Record<string, string> = {
  Applied: "bg-sky/30 text-cobalt",
  Shortlisted: "bg-lilac/40 text-violet",
  Interview: "bg-yellow-100 text-yellow-700",
  Rejected: "bg-red-100 text-red-600",
  Hired: "bg-green-100 text-green-700",
};

// API GET Function
async function authGet<T>(
  path: string,
  token: string
): Promise<T> {
  const res = await fetch(`${API_URL}${path}`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
    cache: "no-store",
  });

  if (!res.ok) {
    throw new Error(`Error ${res.status}`);
  }

  return res.json();
}

// Main Dashboard Component
export default function SeekerDashboard() {
  const router = useRouter();

  const { user, token, loading } = useAuth();

  const [tab, setTab] = useState<
    "apps" | "saved" | "profile"
  >("apps");

  const [apps, setApps] = useState<Application[]>([]);
  const [saved, setSaved] = useState<Saved[]>([]);
  const [profile, setProfile] = useState<Profile | null>(null);

  const [msg, setMsg] = useState("");
  const [error, setError] = useState("");

  // Load Dashboard Data
  const load = useCallback(async () => {
    if (!token) return;

    try {
      const [a, s, p] = await Promise.all([
        authGet<{ applications: Application[] }>(
          "/api/me/applications",
          token
        ),

        authGet<{ saved_jobs: Saved[] }>(
          "/api/me/saved-jobs",
          token
        ),

        authGet<Profile>(
          "/api/me/profile",
          token
        ),
      ]);

      setApps(a.applications);
      setSaved(s.saved_jobs);
      setProfile(p);

    } catch {
      setError(
        "Could not load data. Please try again."
      );
    }
  }, [token]);

  // Upload Resume Function
  async function uploadResume(
    e: ChangeEvent<HTMLInputElement>
  ) {
    const file = e.target.files?.[0];

    if (!file || !token) return;

    setMsg("");
    setError("");

    // File size validation (5 MB)
    if (file.size > 5 * 1024 * 1024) {
      setError("File size must be less than 5 MB.");
      e.target.value = "";
      return;
    }

    // File type validation
    const validExtension = /\.(pdf|docx)$/i.test(file.name);

    if (!validExtension) {
      setError("Only PDF or DOCX. will bi accepted.");
      e.target.value = "";
      return;
    }

    try {
      const fd = new FormData();

      fd.append("file", file);

      const res = await fetch(
        `${API_URL}/api/me/resume`,
        {
          method: "POST",
          headers: {
            Authorization: `Bearer ${token}`,
          },
          body: fd,
        }
      );

      const data = await res.json().catch(() => ({}));

      if (res.ok) {
        setMsg("Uploaded Resume ✔");

        // Refresh profile data
        await load();

      } else {
        setError(
          typeof data.detail === "string"
            ? data.detail
            : "Resume upload failed."
        );
      }

    } catch {
      setError("Resume could not be uploaded, check the API server.");
    }

    // Reset file input
    e.target.value = "";
  }

  // Authentication and Dashboard Check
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

    // eslint-disable-next-line react-hooks/set-state-in-effect
    load();

  }, [loading, user, router, load]);

  // Remove Saved Job
  async function unsave(jobId: number) {
    if (!token) return;

    try {
      await apiPost(
        `/api/me/saved-jobs/${jobId}`,
        {},
        token,
        "DELETE"
      );

      await load();

    } catch {
      setError("Cant remove the Job.");
    }
  }

  // Save Profile
  async function saveProfile(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();

    if (!token || !profile) return;

    setMsg("");
    setError("");

    try {
      await apiPost(
        "/api/me/profile",
        profile,
        token,
        "PUT"
      );

      setMsg("Profile saved✔");

    } catch (err) {
      setError((err as Error).message);
    }
  }

  // Update Profile Fields
  const set = (k: keyof Profile, v: string) => {
    setProfile((p) => {
      if (!p) return p;

      if (k === "experience_years") {
        return {
          ...p,
          experience_years:
            v === "" ? null : Number(v),
        };
      }

      return {
        ...p,
        [k]: v,
      } as Profile;
    });
  };

  // Loading Screen
  if (loading || !user) {
    return null;
  }

  // Dashboard Tabs
  const tabs = [
    {
      id: "apps",
      label: `My Applications (${apps.length})`,
    },
    {
      id: "saved",
      label: `Saved Jobs (${saved.length})`,
    },
    {
      id: "profile",
      label: "Profile",
    },
  ] as const;

  // Profile Fields
  const profileFields: [keyof Profile, string][] = [
    ["first_name", "First name"],
    ["last_name", "Last name"],
    ["phone", "Phone"],
    ["city", "City"],
    ["education", "Education"],
    ["experience_years", "Experience (years)"],
    ["linkedin_url", "LinkedIn URL"],
    ["github_url", "GitHub URL"],
    ["portfolio_url", "Portfolio URL"],
  ];

  return (
    <div>

      {/* Dashboard Header */}
      <section className="bg-mist py-10">
        <div className="mx-auto max-w-7xl px-4">

          <h1 className="text-3xl font-bold">
            Welcome,{" "}
            <span className="text-gradient">
              {user.name.split(" ")[0]}
            </span>
          </h1>

          <p className="mt-1 text-ink/60">
            Manage your application and profile here.
          </p>

        </div>
      </section>

      <div className="mx-auto max-w-7xl px-4 py-8">

        {/* Dashboard Tabs */}
        <div className="flex flex-wrap gap-2 border-b border-ink/10">

          {tabs.map((t) => (
            <button
              key={t.id}
              onClick={() => setTab(t.id)}
              className={`-mb-px border-b-2 px-5 py-3 font-medium ${
                tab === t.id
                  ? "border-brand text-brand"
                  : "border-transparent text-ink/60"
              }`}
            >
              {t.label}
            </button>
          ))}

        </div>

        {/* Success Message */}
        {msg && (
          <p className="mt-4 text-green-600">
            {msg}
          </p>
        )}

        {/* Error Message */}
        {error && (
          <p className="mt-4 text-red-600">
            {error}
          </p>
        )}

        {/* Applications Tab */}
        {tab === "apps" && (
          <div className="mt-6 space-y-4">

            {apps.length === 0 && (
              <p className="text-ink/60">
                No application yet.{" "}
                <Link
                  href="/jobs"
                  className="text-brand"
                >
                  Browse jobs 
                </Link>
              </p>
            )}

            {apps.map((a) => (
              <div
                key={a.application_id}
                className="flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-ink/10 p-5"
              >

                <div>
                  <Link
                    href={`/jobs/${a.job_id}`}
                    className="text-lg font-semibold hover:text-brand"
                  >
                    {a.title}
                  </Link>

                  <p className="text-sm text-ink/60">
                    {a.company_name} • {a.location} • Applied{" "}
                    {new Date(
                      a.applied_date
                    ).toLocaleDateString()}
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

        {/* Saved Jobs Tab */}
        {tab === "saved" && (
          <div className="mt-6 space-y-4">

            {saved.length === 0 && (
              <p className="text-ink/60">
                No saved jobs.
              </p>
            )}

            {saved.map((s) => (
              <div
                key={s.job_id}
                className="flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-ink/10 p-5"
              >

                <div>
                  <Link
                    href={`/jobs/${s.job_id}`}
                    className="text-lg font-semibold hover:text-brand"
                  >
                    {s.title}
                  </Link>

                  <p className="text-sm text-ink/60">
                    {s.company_name} • {s.location} •{" "}
                    {formatSalary(
                      s.salary_min,
                      s.salary_max
                    )}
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

        {/* Profile Tab */}
        {tab === "profile" && profile && (
          <form
            onSubmit={saveProfile}
            className="mt-6 grid max-w-3xl gap-4 md:grid-cols-2"
          >

            {/* Profile Input Fields */}
            {profileFields.map(([k, label]) => (
              <label
                key={k}
                className="block text-sm font-medium"
              >
                {label}

                <input
                  type={
                    k === "experience_years"
                      ? "number"
                      : "text"
                  }
                  min={
                    k === "experience_years"
                      ? 0
                      : undefined
                  }
                  value={String(profile[k] ?? "")}
                  onChange={(e) =>
                    set(k, e.target.value)
                  }
                  className="mt-1 w-full rounded-xl border border-ink/15 px-4 py-2.5 outline-none focus:border-brand"
                />

              </label>
            ))}

            {/* Skills */}
            <label className="block text-sm font-medium md:col-span-2">
              Skills (comma separated)

              <textarea
                rows={2}
                value={profile.skills ?? ""}
                onChange={(e) =>
                  set("skills", e.target.value)
                }
                className="mt-1 w-full rounded-xl border border-ink/15 px-4 py-2.5 outline-none focus:border-brand"
              />

            </label>

            {/* Certifications */}
            <label className="block text-sm font-medium md:col-span-2">
              Certifications

              <textarea
                rows={2}
                value={profile.certifications ?? ""}
                onChange={(e) =>
                  set("certifications", e.target.value)
                }
                className="mt-1 w-full rounded-xl border border-ink/15 px-4 py-2.5 outline-none focus:border-brand"
              />

            </label>

            {/* Resume Upload */}
            <div className="rounded-xl border border-dashed border-ink/20 p-5 md:col-span-2">

              <div className="text-sm font-medium">
                Resume (PDF or DOCX, max 5 MB)
              </div>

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

            {/* Save Profile Button */}
            <div className="md:col-span-2">

              <button
                type="submit"
                className="bg-brand-gradient rounded-xl px-8 py-3 font-semibold text-white"
              >
                Save profile
              </button>

            </div>

          </form>
        )}

      </div>
    </div>
  );
}
