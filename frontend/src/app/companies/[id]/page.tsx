import Link from "next/link";
import { notFound } from "next/navigation";
import { API_URL, formatSalary } from "@/lib/api";

type Company = {
  employer_id: number;
  company_name: string;
  industry: string | null;
  location: string | null;
  company_description: string | null;
  website_url: string | null;
  company_size: string | null;
  founded_year: number | null;
  linkedin_url: string | null;
  is_verified: number;
};

type CompanyJob = {
  job_id: number;
  title: string;
  location: string | null;
  job_type: string | null;
  category: string | null;
  salary_min: number | null;
  salary_max: number | null;
};

export default async function CompanyDetail({
  params,
}: {
  params: Promise<{ id: string }>;
}) {
  const { id } = await params;
  const res = await fetch(`${API_URL}/api/companies/${id}`, { cache: "no-store" });
  if (res.status === 404) notFound();
  if (!res.ok) throw new Error("Failed to load company");
  const { company, jobs } = (await res.json()) as {
    company: Company;
    jobs: CompanyJob[];
  };

  const facts = [
    ["Industry", company.industry],
    ["Location", company.location],
    ["Company size", company.company_size],
    ["Founded", company.founded_year],
  ].filter(([, v]) => v);

  return (
    <div>
      <section className="bg-mist py-10">
        <div className="mx-auto max-w-7xl px-4">
          <Link href="/companies" className="text-sm text-brand">
            ← Back to companies
          </Link>
          <div className="mt-4 flex items-center gap-5">
            <div className="bg-brand-gradient flex h-16 w-16 items-center justify-center rounded-2xl text-2xl font-bold text-white">
              {company.company_name.charAt(0).toUpperCase()}
            </div>
            <div>
              <h1 className="text-3xl font-bold">
                {company.company_name}
                {company.is_verified ? <span className="ml-2 text-brand">✔</span> : null}
              </h1>
              <p className="text-ink/60">{company.industry || "Company"}</p>
            </div>
          </div>
        </div>
      </section>

      <div className="mx-auto grid max-w-7xl gap-8 px-4 py-10 lg:grid-cols-3">
        <div className="space-y-8 lg:col-span-2">
          <section>
            <h2 className="mb-3 text-xl font-bold">About the company</h2>
            <p className="whitespace-pre-line leading-relaxed text-ink/80">
              {company.company_description || "No description provided yet."}
            </p>
          </section>

          <section>
            <h2 className="mb-4 text-xl font-bold">Open positions ({jobs.length})</h2>
            {jobs.length === 0 && <p className="text-ink/60">No open positions right now.</p>}
            <div className="space-y-4">
              {jobs.map((j) => (
                <Link
                  key={j.job_id}
                  href={`/jobs/${j.job_id}`}
                  className="flex flex-wrap items-center justify-between gap-3 rounded-2xl border border-ink/10 p-5 transition hover:border-brand/40 hover:shadow-lg"
                >
                  <div>
                    <div className="text-lg font-semibold">{j.title}</div>
                    <div className="text-sm text-ink/60">
                      {j.location} • {j.job_type}
                      {j.category ? ` • ${j.category}` : ""}
                    </div>
                  </div>
                  <div className="text-sm font-semibold text-brand">
                    {formatSalary(j.salary_min, j.salary_max)}
                  </div>
                </Link>
              ))}
            </div>
          </section>
        </div>

        <aside className="h-fit rounded-2xl border border-ink/10 p-6">
          <h3 className="mb-4 font-bold">Company info</h3>
          <dl className="space-y-3 text-sm">
            {facts.map(([k, v]) => (
              <div key={k as string} className="flex justify-between gap-4">
                <dt className="text-ink/60">{k}</dt>
                <dd className="font-medium">{v}</dd>
              </div>
            ))}
          </dl>
          <div className="mt-5 space-y-2 text-sm">
            {company.website_url && (
              <a href={company.website_url} target="_blank" rel="noreferrer" className="block text-brand">
                🌐 Website
              </a>
            )}
            {company.linkedin_url && (
              <a href={company.linkedin_url} target="_blank" rel="noreferrer" className="block text-brand">
                in LinkedIn
              </a>
            )}
          </div>
        </aside>
      </div>
    </div>
  );
}