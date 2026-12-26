"use client";
import { useRouter } from "next/navigation";
import { useCallback, useEffect, useState } from "react";
import PieCard, { Slice } from "@/components/PieCard";
import { API_URL } from "@/lib/api";
import { apiPost, useAuth } from "@/lib/auth";

type Stats = {
  users: number;
  jobs: number;
  applications: number;
  verified_employers: number;
  users_by_role: Slice[];
  apps_by_status: Slice[];
  jobs_by_category: Slice[];
};

type AdminUser = {
  user_id: number;
  name: string;
  email: string;
  role: string;
  is_active: number;
  created_at: string;
  employer_id: number | null;
  is_verified: number | null;
};

type AdminJob = {
  job_id: number;
  title: string;
  location: string | null;
  job_type: string | null;
  is_active: number;
  applications_count: number;
  company_name: string;
};

async function authGet<T>(path: string, token: string): Promise<T> {
  const res = await fetch(`${API_URL}${path}`, {
    headers: { Authorization: `Bearer ${token}` },
    cache: "no-store",
  });
  if (!res.ok) throw new Error(`Error ${res.status}`);
  return res.json();
}

export default function AdminPage() {
  const router = useRouter();
  const { user, token, loading } = useAuth();
  const [tab, setTab] = useState<"overview" | "users" | "jobs">("overview");
  const [stats, setStats] = useState<Stats | null>(null);
  const [users, setUsers] = useState<AdminUser[]>([]);
  const [jobs, setJobs] = useState<AdminJob[]>([]);
  const [error, setError] = useState("");

  const load = useCallback(async () => {
    if (!token) return;
    try {
      const [s, u, j] = await Promise.all([
        authGet<Stats>("/api/admin/stats", token),
        authGet<{ users: AdminUser[] }>("/api/admin/users", token),
        authGet<{ jobs: AdminJob[] }>("/api/admin/jobs", token),
      ]);
      setStats(s);
      setUsers(u.users);
      setJobs(j.jobs);
    } catch {
      setError("Could not load admin data.");
    }
  }, [token]);

  useEffect(() => {
    if (loading) return;
    if (!user) {
      router.replace("/login?next=/admin");
      return;
    }
    if (user.role !== "admin") {
      router.replace("/");
      return;
    }
    // eslint-disable-next-line react-hooks/set-state-in-effect
    load();
  }, [loading, user, router, load]);

  async function toggleUser(id: number) {
    if (!token) return;
    try {
      await apiPost(`/api/admin/users/${id}/toggle`, {}, token, "PUT");
      load();
    } catch (e) {
      setError((e as Error).message);
    }
  }

  async function toggleVerify(employerId: number) {
    if (!token) return;
    await apiPost(`/api/admin/employers/${employerId}/verify`, {}, token, "PUT");
    load();
  }

  async function deleteJob(id: number) {
    if (!token) return;
    if (!confirm("Delete this job and all its applications?")) return;
    await apiPost(`/api/admin/jobs/${id}`, {}, token, "DELETE");
    load();
  }

  if (loading || !user || user.role !== "admin") return null;

  const cards = stats
    ? [
        { label: "Total users", value: stats.users, icon: "👥" },
        { label: "Total jobs", value: stats.jobs, icon: "💼" },
        { label: "Applications", value: stats.applications, icon: "📩" },
        { label: "Verified employers", value: stats.verified_employers, icon: "✔" },
      ]
    : [];

  return (
    <div>
      <section className="bg-mist py-10">
        <div className="mx-auto max-w-7xl px-4">
          <h1 className="text-3xl font-bold">
            Admin <span className="text-gradient">Dashboard</span>
          </h1>
          <p className="mt-1 text-ink/60">Overview and management of the whole platform</p>
        </div>
      </section>

      <div className="mx-auto max-w-7xl px-4 py-8">
        <div className="flex gap-2 border-b border-ink/10">
          {(
            [
              ["overview", "Overview"],
              ["users", `Users (${users.length})`],
              ["jobs", `Jobs (${jobs.length})`],
            ] as const
          ).map(([id, label]) => (
            <button
              key={id}
              onClick={() => setTab(id)}
              className={`-mb-px border-b-2 px-5 py-3 font-medium ${
                tab === id ? "border-brand text-brand" : "border-transparent text-ink/60"
              }`}
            >
              {label}
            </button>
          ))}
        </div>

        {error && <p className="mt-4 text-red-600">{error}</p>}

        {tab === "overview" && stats && (
          <div className="mt-8 space-y-8">
            <div className="grid grid-cols-2 gap-5 lg:grid-cols-4">
              {cards.map((c) => (
                <div key={c.label} className="rounded-2xl border border-ink/10 bg-white p-6">
                  <div className="flex h-11 w-11 items-center justify-center rounded-full bg-mist text-xl">
                    {c.icon}
                  </div>
                  <div className="text-gradient mt-4 text-3xl font-bold">{c.value}</div>
                  <div className="text-sm text-ink/60">{c.label}</div>
                </div>
              ))}
            </div>

            <div className="grid gap-5 lg:grid-cols-3">
              <PieCard title="Applications by status" data={stats.apps_by_status} />
              <PieCard title="Jobs by category" data={stats.jobs_by_category} />
              <PieCard title="Users by role" data={stats.users_by_role} />
            </div>
          </div>
        )}

        {tab === "users" && (
          <div className="mt-6 overflow-x-auto rounded-2xl border border-ink/10">
            <table className="w-full text-left text-sm">
              <thead className="bg-mist text-ink/70">
                <tr>
                  <th className="px-4 py-3">Name</th>
                  <th className="px-4 py-3">Email</th>
                  <th className="px-4 py-3">Role</th>
                  <th className="px-4 py-3">Status</th>
                  <th className="px-4 py-3">Actions</th>
                </tr>
              </thead>
              <tbody>
                {users.map((u) => (
                  <tr key={u.user_id} className="border-t border-ink/10">
                    <td className="px-4 py-3 font-medium">
                      {u.name}
                      {u.is_verified ? <span className="ml-1 text-brand">✔</span> : null}
                    </td>
                    <td className="px-4 py-3 text-ink/70">{u.email}</td>
                    <td className="px-4 py-3 capitalize">{u.role}</td>
                    <td className="px-4 py-3">
                      <span className={u.is_active ? "text-green-600" : "text-red-500"}>
                        {u.is_active ? "Active" : "Deactivated"}
                      </span>
                    </td>
                    <td className="space-x-2 px-4 py-3">
                      {u.employer_id && (
                        <button
                          onClick={() => toggleVerify(u.employer_id as number)}
                          className="rounded-full border border-brand px-3 py-1 text-brand"
                        >
                          {u.is_verified ? "Unverify" : "Verify"}
                        </button>
                      )}
                      {u.user_id !== user.user_id && (
                        <button
                          onClick={() => toggleUser(u.user_id)}
                          className="rounded-full border border-ink/20 px-3 py-1"
                        >
                          {u.is_active ? "Deactivate" : "Activate"}
                        </button>
                      )}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}

        {tab === "jobs" && (
          <div className="mt-6 overflow-x-auto rounded-2xl border border-ink/10">
            <table className="w-full text-left text-sm">
              <thead className="bg-mist text-ink/70">
                <tr>
                  <th className="px-4 py-3">Title</th>
                  <th className="px-4 py-3">Company</th>
                  <th className="px-4 py-3">Location</th>
                  <th className="px-4 py-3">Applicants</th>
                  <th className="px-4 py-3">Status</th>
                  <th className="px-4 py-3">Actions</th>
                </tr>
              </thead>
              <tbody>
                {jobs.map((j) => (
                  <tr key={j.job_id} className="border-t border-ink/10">
                    <td className="px-4 py-3 font-medium">{j.title}</td>
                    <td className="px-4 py-3 text-ink/70">{j.company_name}</td>
                    <td className="px-4 py-3 text-ink/70">{j.location}</td>
                    <td className="px-4 py-3">{j.applications_count}</td>
                    <td className="px-4 py-3">
                      <span className={j.is_active ? "text-green-600" : "text-red-500"}>
                        {j.is_active ? "Open" : "Closed"}
                      </span>
                    </td>
                    <td className="px-4 py-3">
                      <button
                        onClick={() => deleteJob(j.job_id)}
                        className="rounded-full border border-red-300 px-3 py-1 text-red-500"
                      >
                        Delete
                      </button>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}