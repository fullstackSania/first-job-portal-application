import Link from "next/link";
import JobCard from "@/components/JobCard";
import { apiGet, FilterOptions, JobsResponse } from "@/lib/api";

type SP = { [key: string]: string | undefined };

export default async function JobsPage({
  searchParams,
}: {
  searchParams: Promise<SP>;
}) {
  const sp = await searchParams;

  const params = new URLSearchParams();
  (["q", "location", "category", "job_type", "min_salary", "page"] as const).forEach(
    (k) => {
      if (sp[k]) params.set(k, sp[k] as string);
    }
  );
  params.set("limit", "8");

  let data: JobsResponse | null = null;
  let filters: FilterOptions | null = null;
  let error = false;

  try {
    [data, filters] = await Promise.all([
      apiGet<JobsResponse>(`/api/jobs?${params.toString()}`),
      apiGet<FilterOptions>("/api/jobs/meta/filters"),
    ]);
  } catch {
    error = true;
  }

  const page = Number(sp.page || 1);
  const pageLink = (p: number) => {
    const n = new URLSearchParams(params);
    n.set("page", String(p));
    n.delete("limit");
    return `/jobs?${n.toString()}`;
  };

  return (
    <div>
      <section className="bg-mist py-12">
        <div className="mx-auto max-w-7xl px-4">
          <h1 className="text-3xl font-bold md:text-4xl">
            Find your <span className="text-gradient">next job</span>
          </h1>
          <form className="mt-6 flex flex-col gap-3 rounded-2xl bg-white p-3 shadow-lg md:flex-row">
            <input
              name="q"
              defaultValue={sp.q}
              placeholder="Job title, skill or company"
              className="flex-1 rounded-xl px-4 py-3 outline-none"
            />
            <input
              name="location"
              defaultValue={sp.location}
              placeholder="City"
              className="rounded-xl px-4 py-3 outline-none md:w-48 md:border-l md:border-ink/10"
            />
            <button className="bg-brand-gradient rounded-xl px-8 py-3 font-semibold text-white">
              Search
            </button>
          </form>
        </div>
      </section>

      <div className="mx-auto grid max-w-7xl gap-8 px-4 py-10 lg:grid-cols-4">
        {/* Filters */}
        <aside className="h-fit rounded-2xl border border-ink/10 p-5 lg:col-span-1">
          <form className="space-y-5">
            <input type="hidden" name="q" value={sp.q || ""} />
            <input type="hidden" name="location" value={sp.location || ""} />

            <div>
              <label className="mb-2 block text-sm font-semibold">Category</label>
              <select
                name="category"
                defaultValue={sp.category || ""}
                className="w-full rounded-lg border border-ink/15 px-3 py-2"
              >
                <option value="">All</option>
                {filters?.categories.map((c) => (
                  <option key={c.category} value={c.category}>
                    {c.category} ({c.count})
                  </option>
                ))}
              </select>
            </div>

            <div>
              <label className="mb-2 block text-sm font-semibold">Job type</label>
              <select
                name="job_type"
                defaultValue={sp.job_type || ""}
                className="w-full rounded-lg border border-ink/15 px-3 py-2"
              >
                <option value="">All</option>
                {filters?.job_types.map((t) => (
                  <option key={t} value={t}>
                    {t}
                  </option>
                ))}
              </select>
            </div>

            <div>
              <label className="mb-2 block text-sm font-semibold">
                Minimum salary (Rs)
              </label>
              <input
                name="min_salary"
                type="number"
                defaultValue={sp.min_salary}
                placeholder="e.g. 50000"
                className="w-full rounded-lg border border-ink/15 px-3 py-2"
              />
            </div>

            <button className="bg-brand-gradient w-full rounded-lg py-2.5 font-semibold text-white">
              Apply filters
            </button>
            <Link href="/jobs" className="block text-center text-sm text-brand">
              Clear all
            </Link>
          </form>
        </aside>

        {/* Results */}
        <div className="lg:col-span-3">
          {error && (
            <div className="rounded-xl bg-red-50 p-4 text-red-700">
              Jobs load nahi hue. Check karo ke API server chal raha hai
              (localhost:8000).
            </div>
          )}

          {data && (
            <>
              <p className="mb-4 text-sm text-ink/60">
                {data.total} job{data.total === 1 ? "" : "s"} found
              </p>

              {data.jobs.length === 0 ? (
                <div className="rounded-2xl border border-dashed border-ink/20 p-10 text-center text-ink/60">
                  Koi job nahi mili. Filters change karke dekho.
                </div>
              ) : (
                <div className="grid gap-5 md:grid-cols-2">
                  {data.jobs.map((j) => (
                    <JobCard key={j.job_id} job={j} />
                  ))}
                </div>
              )}

              {data.pages > 1 && (
                <div className="mt-8 flex items-center justify-center gap-3">
                  {page > 1 && (
                    <Link
                      href={pageLink(page - 1)}
                      className="rounded-lg border border-ink/15 px-4 py-2"
                    >
                      ← Previous
                    </Link>
                  )}
                  <span className="text-sm text-ink/60">
                    Page {data.page} of {data.pages}
                  </span>
                  {page < data.pages && (
                    <Link
                      href={pageLink(page + 1)}
                      className="rounded-lg border border-ink/15 px-4 py-2"
                    >
                      Next →
                    </Link>
                  )}
                </div>
              )}
            </>
          )}
        </div>
      </div>
    </div>
  );
}