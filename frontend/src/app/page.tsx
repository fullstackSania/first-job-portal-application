import Link from "next/link";

const categories = [
  { name: "IT & Software", icon: "💻" },
  { name: "Marketing", icon: "📣" },
  { name: "Healthcare", icon: "🩺" },
  { name: "Education", icon: "🎓" },
  { name: "Finance", icon: "💰" },
  { name: "Design", icon: "🎨" },
  { name: "Engineering", icon: "🛠️" },
  { name: "Sales", icon: "📈" },
];

const stats = [
  { value: "4+", label: "Live Jobs" },
  { value: "3", label: "Companies" },
  { value: "3", label: "Job Seekers" },
];

export default function Home() {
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
            <input
              name="q"
              placeholder="Job title, skill or company"
              className="flex-1 rounded-xl px-4 py-3 outline-none placeholder:text-ink/40"
            />
            <input
              name="location"
              placeholder="City"
              className="rounded-xl px-4 py-3 outline-none placeholder:text-ink/40 md:w-48 md:border-l md:border-ink/10"
            />
            <button className="bg-brand-gradient rounded-xl px-8 py-3 font-semibold text-white hover:opacity-90">
              Search
            </button>
          </form>

          <div className="mt-12 flex justify-center gap-10 md:gap-16">
            {stats.map((s) => (
              <div key={s.label}>
                <div className="text-gradient text-3xl font-bold md:text-4xl">{s.value}</div>
                <div className="text-sm text-ink/60">{s.label}</div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Categories */}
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
              key={c.name}
              href={`/jobs?category=${encodeURIComponent(c.name)}`}
              className="group rounded-2xl border border-ink/10 bg-white p-6 text-center transition hover:-translate-y-1 hover:border-brand/40 hover:shadow-xl hover:shadow-brand/10"
            >
              <div className="mx-auto flex h-14 w-14 items-center justify-center rounded-full bg-mist text-2xl group-hover:bg-brand-gradient">
                {c.icon}
              </div>
              <div className="mt-4 font-semibold">{c.name}</div>
            </Link>
          ))}
        </div>
      </section>

      {/* CTA */}
      <section className="mx-auto max-w-7xl px-4 pb-20">
        <div className="bg-brand-gradient rounded-3xl px-6 py-14 text-center text-white">
          <h2 className="text-3xl font-bold">Hiring? Post your job today</h2>
          <p className="mx-auto mt-3 max-w-xl text-white/80">
            Reach thousands of candidates and manage applications easily.
          </p>
          <Link
            href="/signup"
            className="mt-7 inline-block rounded-full bg-white px-8 py-3 font-semibold text-cobalt hover:opacity-90"
          >
            Post a Job
          </Link>
        </div>
      </section>
    </>
  );
}