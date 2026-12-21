import Link from "next/link";
import { apiGet } from "@/lib/api";

type Company = {
  employer_id: number;
  company_name: string;
  industry: string | null;
  location: string | null;
  company_description: string | null;
  is_verified: number;
  open_jobs: number;
};

export default async function CompaniesPage() {
  let companies: Company[] = [];
  let error = false;
  try {
    const r = await apiGet<{ companies: Company[] }>("/api/companies");
    companies = r.companies;
  } catch {
    error = true;
  }

  return (
    <div>
      <section className="bg-mist py-12">
        <div className="mx-auto max-w-7xl px-4">
          <h1 className="text-3xl font-bold md:text-4xl">
            Top <span className="text-gradient">companies</span> hiring
          </h1>
          <p className="mt-2 text-ink/60">Explore employers and their open positions</p>
        </div>
      </section>

      <div className="mx-auto max-w-7xl px-4 py-10">
        {error && (
          <div className="rounded-xl bg-red-50 p-4 text-red-700">
            Could not load companies. Please try again later.
          </div>
        )}
        {!error && companies.length === 0 && (
          <p className="text-ink/60">No companies yet.</p>
        )}

        <div className="grid gap-5 md:grid-cols-2 lg:grid-cols-3">
          {companies.map((c) => (
            <Link
              key={c.employer_id}
              href={`/companies/${c.employer_id}`}
              className="block rounded-2xl border border-ink/10 bg-white p-6 transition hover:-translate-y-1 hover:border-brand/40 hover:shadow-xl hover:shadow-brand/10"
            >
              <div className="flex items-center gap-4">
                <div className="bg-brand-gradient flex h-14 w-14 items-center justify-center rounded-xl text-xl font-bold text-white">
                  {c.company_name.charAt(0).toUpperCase()}
                </div>
                <div>
                  <h3 className="text-lg font-semibold">
                    {c.company_name}
                    {c.is_verified ? <span className="ml-1 text-brand">✔</span> : null}
                  </h3>
                  <p className="text-sm text-ink/60">{c.industry || "Company"}</p>
                </div>
              </div>
              {c.company_description && (
                <p className="mt-4 line-clamp-2 text-sm text-ink/70">
                  {c.company_description}
                </p>
              )}
              <div className="mt-4 flex items-center justify-between text-sm">
                <span className="text-ink/60">📍 {c.location || "N/A"}</span>
                <span className="rounded-full bg-mist px-3 py-1 font-medium text-brand">
                  {c.open_jobs} open job{c.open_jobs === 1 ? "" : "s"}
                </span>
              </div>
            </Link>
          ))}
        </div>
      </div>
    </div>
  );
}