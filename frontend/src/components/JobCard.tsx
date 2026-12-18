import Link from "next/link";
import { Job, formatSalary } from "@/lib/api";

export default function JobCard({ job }: { job: Job }) {
  return (
    <Link
      href={`/jobs/${job.job_id}`}
      className="block rounded-2xl border border-ink/10 bg-white p-6 transition hover:-translate-y-1 hover:border-brand/40 hover:shadow-xl hover:shadow-brand/10"
    >
      <div className="flex items-start justify-between gap-4">
        <div className="flex items-center gap-4">
          <div className="bg-brand-gradient flex h-12 w-12 items-center justify-center rounded-xl text-lg font-bold text-white">
            {job.company_name.charAt(0).toUpperCase()}
          </div>
          <div>
            <h3 className="text-lg font-semibold">{job.title}</h3>
            <p className="text-sm text-ink/60">{job.company_name}</p>
          </div>
        </div>
        {job.is_featured ? (
          <span className="rounded-full bg-lilac/40 px-3 py-1 text-xs font-semibold text-violet">
            Featured
          </span>
        ) : null}
      </div>

      <div className="mt-4 flex flex-wrap gap-2 text-sm">
        {job.location && (
          <span className="rounded-full bg-mist px-3 py-1">📍 {job.location}</span>
        )}
        {job.job_type && (
          <span className="rounded-full bg-mist px-3 py-1">{job.job_type}</span>
        )}
        {job.category && (
          <span className="rounded-full bg-mist px-3 py-1">{job.category}</span>
        )}
      </div>

      <div className="mt-4 text-sm font-semibold text-brand">
        {formatSalary(job.salary_min, job.salary_max)}
      </div>
    </Link>
  );
}