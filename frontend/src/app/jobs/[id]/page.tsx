import Link from "next/link";
import { notFound } from "next/navigation";
import JobCard from "@/components/JobCard";
import ApplyPanel from "@/components/ApplyPanel";
import { API_URL, Job, formatSalary } from "@/lib/api";

export default async function JobDetail({
  params,
}: {
  params: Promise<{ id: string }>;
}) {
  const { id } = await params;
  const res = await fetch(`${API_URL}/api/jobs/${id}`, { cache: "no-store" });
  if (res.status === 404) notFound();
  if (!res.ok) throw new Error("Failed to load job");
  const { job, related } = (await res.json()) as { job: Job; related: Job[] };

  const skills = (job.skills_required || "")
    .split(",")
    .map((s) => s.trim())
    .filter(Boolean);
  const reqs = job.requirements
    .split(/\n|,/)
    .map((s) => s.trim())
    .filter(Boolean);

  return (
    <div>
      <section className="bg-mist py-10">
        <div className="mx-auto max-w-7xl px-4">
          <Link href="/jobs" className="text-sm text-brand">
            ← Back to jobs
          </Link>
          <div className="mt-4 flex items-center gap-5">
            <div className="bg-brand-gradient flex h-16 w-16 items-center justify-center rounded-2xl text-2xl font-bold text-white">
              {job.company_name.charAt(0).toUpperCase()}
            </div>
            <div>
              <h1 className="text-3xl font-bold">{job.title}</h1>
              <p className="text-ink/60">
                {job.company_name}
                {job.is_verified ? " ✔ Verified" : ""}
              </p>
            </div>
          </div>
        </div>
      </section>

      <div className="mx-auto grid max-w-7xl gap-8 px-4 py-10 lg:grid-cols-3">
        <div className="space-y-8 lg:col-span-2">
          <div className="flex flex-wrap gap-2 text-sm">
            {job.location && <span className="rounded-full bg-mist px-4 py-1.5">📍 {job.location}</span>}
            {job.job_type && <span className="rounded-full bg-mist px-4 py-1.5">{job.job_type}</span>}
            {job.category && <span className="rounded-full bg-mist px-4 py-1.5">{job.category}</span>}
            {job.experience_required && (
              <span className="rounded-full bg-mist px-4 py-1.5">{job.experience_required}</span>
            )}
          </div>

          <section>
            <h2 className="mb-3 text-xl font-bold">Job description</h2>
            <p className="whitespace-pre-line leading-relaxed text-ink/80">
              {job.description}
            </p>
          </section>

          <section>
            <h2 className="mb-3 text-xl font-bold">Requirements</h2>
            <ul className="list-disc space-y-2 pl-5 text-ink/80">
              {reqs.map((r, i) => (
                <li key={i}>{r}</li>
              ))}
            </ul>
          </section>

          {skills.length > 0 && (
            <section>
              <h2 className="mb-3 text-xl font-bold">Skills</h2>
              <div className="flex flex-wrap gap-2">
                {skills.map((s) => (
                  <span key={s} className="rounded-full bg-lilac/30 px-4 py-1.5 text-sm text-violet">
                    {s}
                  </span>
                ))}
              </div>
            </section>
          )}
        </div>

        <aside className="space-y-6">
          <div className="rounded-2xl border border-ink/10 p-6">
            <div className="text-sm text-ink/60">Salary</div>
            <div className="text-gradient text-2xl font-bold">
              {formatSalary(job.salary_min, job.salary_max)}
            </div>
            <ApplyPanel jobId={job.job_id} />
          </div>
        </aside>
      </div>

      {related.length > 0 && (
        <section className="mx-auto max-w-7xl px-4 pb-16">
          <h2 className="mb-5 text-2xl font-bold">Similar jobs</h2>
          <div className="grid gap-5 md:grid-cols-3">
            {related.map((j) => (
              <JobCard key={j.job_id} job={j} />
            ))}
          </div>
        </section>
      )}
    </div>
  );
}