import Link from "next/link";
import JobCard from "@/components/JobCard";
import { apiGet, FilterOptions, JobsResponse } from "@/lib/api";

type Stats = { jobs: number; companies: number; seekers: number };

const categoryIcons: Record<string, string> = {
  "IT & Software": "💻",
  Marketing: "📣",
  Healthcare: "🩺",
  Education: "🎓",
  Finance: "💰",
  Design: "🎨",
  Engineering: "🛠️",
  Sales: "📈",
};

const steps = [
  { n: "1", title: "Create account", text: "Job seeker ya employer ke taur par free signup karo." },
  { n: "2", title: "Search & apply", text: "Filters se apni pasand ki job dhundo aur ek click me apply karo." },
  { n: "3", title: "Track progress", text: "Dashboard me application ka status live dekho." },
];

export default async function Home() {
  let stats: Stats = { jobs: 0, companies: 0, seekers: 0 };
  let featured: JobsResponse["jobs"] = [];
  let categories: FilterOptions["categories"] = [];

  try {
    const [s, f, c] = await Promise.all([
      apiGet<Stats>("/api/jobs/meta/stats"),
      apiGet<JobsResponse>("/api/jobs?limit=6"),
      apiGet<FilterOptions>("/api/jobs/meta/filters"),
    ]);
    stats = s;
    featured = f.jobs;
    categories = c.categories;
  } catch {
    // API band ho to page phir bhi khule
  }

  const statList = [
    { value: stats.jobs, label: "Live Jobs" },
    { value: stats.companies, label: "Companies" },
    { value: stats.seekers, label: "Job Seekers" },
  ];

  return (
    <>
      {/* Hero */}
      <section className="relative overflow-hidden bg-mist">
        <div className="pointer-events-none absolute -left-24 -top-24 h-96 w-96 rounded-full bg-sky/40 blur-3xl" />
        <div className="pointer-events-none absolute -right-24 top-10 h-96 w-96 rounded-full bg-violet/30 blur-3xl" />

        <div className="relative mx-auto max-w-5xl px-4 py-24 text-center">
          <span className="inline-block rounded-full border border-brand/20 bg-white px-4 py-1 text-sm font-medium text-brand">
            ✨ Your next opportunity starts here
          </span>
          <h1 className="mt-6 text-4xl font-bold leading-tight md:text-6xl">
            Find the job that <span className="text-gradient">fits your future</span>
          </h1>
          <p className="mx-auto mt-5 max-w-2xl text-lg text-ink/70">
            Search jobs, apply in one click and track your applications, all in one place.
          </p>

          <form
            action="/jobs"
            method="get"
            className="mx-auto mt-10 flex max-w-3xl flex-col gap-3 rounded-2xl bg-white p-3 shadow-xl shadow-brand/10 md:flex-row"
          >
            <input name="q" placeholder="Job title, skill or company" className="flex-1 rounded-xl px-4 py-3 outline-none placeholder:text-ink/40" />
            <input name="location" placeholder="City" className="rounded-xl px-4 py-3 outline-none placeholder:text-ink/40 md:w-48 md:border-l md:border-ink/10" />
            <button className="bg-brand-gradient rounded-xl px-8 py-3 font-semibold text-white hover:opacity-90">
              Search
            </button>
          </form>

          <div className="mt-12 flex justify-center gap-10 md:gap-16">
            {statList.map((s) => (
              <div key={s.label}>
                <div className="text-gradient text-3xl font-bold md:text-4xl">{s.value}</div>
                <div className="text-sm text-ink/60">{s.label}</div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Categories (real counts) */}
      {categories.length > 0 && (
        <section className="mx-auto max-w-7xl px-4 py-20">
          <div className="text-center">
            <h2 className="text-3xl font-bold md:text-4xl">
              Browse by <span className="text-gradient">category</span>
            </h2>
            <p className="mt-3 text-ink/60">Explore jobs in the field you love</p>
          </div>
          <div className="mt-10 grid grid-cols-2 gap-5 md:grid-cols-4">
            {categories.map((c) => (
              <Link
                key={c.category}
                href={`/jobs?category=${encodeURIComponent(c.category)}`}
                className="group rounded-2xl border border-ink/10 bg-white p-6 text-center transition hover:-translate-y-1 hover:border-brand/40 hover:shadow-xl hover:shadow-brand/10"
              >
                <div className="mx-auto flex h-14 w-14 items-center justify-center rounded-full bg-mist text-2xl">
                  {categoryIcons[c.category] || "💼"}
                </div>
                <div className="mt-4 font-semibold">{c.category}</div>
                <div className="text-sm text-ink/50">
                  {c.count} job{c.count === 1 ? "" : "s"}
                </div>
              </Link>
            ))}
          </div>
        </section>
      )}

      {/* Featured / latest jobs */}
      {featured.length > 0 && (
        <section className="bg-mist py-20">
          <div className="mx-auto max-w-7xl px-4">
            <div className="flex items-end justify-between">
              <h2 className="text-3xl font-bold md:text-4xl">
                Latest <span className="text-gradient">jobs</span>
              </h2>
              <Link href="/jobs" className="font-medium text-brand">View all →</Link>
            </div>
            <div className="mt-8 grid gap-5 md:grid-cols-2 lg:grid-cols-3">
              {featured.map((j) => (
                <JobCard key={j.job_id} job={j} />
              ))}
            </div>
          </div>
        </section>
      )}

      {/* How it works */}
      <section className="mx-auto max-w-7xl px-4 py-20">
        <h2 className="text-center text-3xl font-bold md:text-4xl">
          How it <span className="text-gradient">works</span>
        </h2>
        <div className="mt-10 grid gap-6 md:grid-cols-3">
          {steps.map((s) => (
            <div key={s.n} className="rounded-2xl border border-ink/10 p-8 text-center">
              <div className="bg-brand-gradient mx-auto flex h-12 w-12 items-center justify-center rounded-full text-lg font-bold text-white">
                {s.n}
              </div>
              <h3 className="mt-4 text-xl font-semibold">{s.title}</h3>
              <p className="mt-2 text-ink/60">{s.text}</p>
            </div>
          ))}
        </div>
      </section>

      {/* CTA */}
      <section className="mx-auto max-w-7xl px-4 pb-20">
        <div className="bg-brand-gradient rounded-3xl px-6 py-14 text-center text-white">
          <h2 className="text-3xl font-bold">Hiring? Post your job today</h2>
          <p className="mx-auto mt-3 max-w-xl text-white/80">
            Reach candidates and manage applications easily.
          </p>
          <Link href="/signup" className="mt-7 inline-block rounded-full bg-white px-8 py-3 font-semibold text-cobalt hover:opacity-90">
            Post a Job
          </Link>
        </div>
      </section>
    </>
  );
}