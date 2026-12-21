import Link from "next/link";

const features = [
  { icon: "🔍", title: "Smart job search", text: "Search by title, skill, location, category and salary." },
  { icon: "⚡", title: "One-click apply", text: "Apply to jobs quickly with your saved profile and resume." },
  { icon: "📊", title: "Track applications", text: "See status updates from Applied to Hired in real time." },
  { icon: "🏢", title: "For employers", text: "Post jobs, review applicants and download resumes easily." },
  { icon: "🔒", title: "Secure accounts", text: "Encrypted passwords and role-based access for everyone." },
  { icon: "📱", title: "Works everywhere", text: "A responsive design that works on mobile and desktop." },
];

export default function AboutPage() {
  return (
    <div>
      <section className="relative overflow-hidden bg-mist">
        <div className="pointer-events-none absolute -left-24 -top-24 h-80 w-80 rounded-full bg-sky/40 blur-3xl" />
        <div className="pointer-events-none absolute -right-24 top-10 h-80 w-80 rounded-full bg-violet/30 blur-3xl" />
        <div className="relative mx-auto max-w-4xl px-4 py-20 text-center">
          <h1 className="text-4xl font-bold md:text-5xl">
            About <span className="text-gradient">JobPortal</span>
          </h1>
          <p className="mx-auto mt-5 max-w-2xl text-lg text-ink/70">
            JobPortal connects job seekers with employers. Our goal is to make hiring
            and job hunting simple, fast and transparent for everyone.
          </p>
        </div>
      </section>

      <section className="mx-auto max-w-7xl px-4 py-20">
        <h2 className="text-center text-3xl font-bold">
          What we <span className="text-gradient">offer</span>
        </h2>
        <div className="mt-10 grid gap-6 md:grid-cols-2 lg:grid-cols-3">
          {features.map((f) => (
            <div key={f.title} className="rounded-2xl border border-ink/10 p-7 transition hover:shadow-xl hover:shadow-brand/10">
              <div className="flex h-12 w-12 items-center justify-center rounded-full bg-mist text-2xl">
                {f.icon}
              </div>
              <h3 className="mt-4 text-lg font-semibold">{f.title}</h3>
              <p className="mt-2 text-ink/60">{f.text}</p>
            </div>
          ))}
        </div>
      </section>

      <section className="mx-auto max-w-7xl px-4 pb-20">
        <div className="bg-brand-gradient rounded-3xl px-6 py-14 text-center text-white">
          <h2 className="text-3xl font-bold">Ready to get started?</h2>
          <p className="mx-auto mt-3 max-w-xl text-white/80">
            Create a free account and find your next opportunity today.
          </p>
          <div className="mt-7 flex flex-wrap justify-center gap-3">
            <Link href="/signup" className="rounded-full bg-white px-8 py-3 font-semibold text-cobalt">
              Sign up
            </Link>
            <Link href="/jobs" className="rounded-full border border-white/60 px-8 py-3 font-semibold text-white">
              Browse jobs
            </Link>
          </div>
        </div>
      </section>
    </div>
  );
}