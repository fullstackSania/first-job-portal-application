export const API_URL =
  process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export type Job = {
  job_id: number;
  title: string;
  description: string;
  requirements: string;
  location: string | null;
  salary_min: number | null;
  salary_max: number | null;
  job_type: string | null;
  is_featured: number;
  posted_date: string;
  experience_required: string | null;
  category: string | null;
  skills_required: string | null;
  company_name: string;
  logo_path: string | null;
  industry: string | null;
  is_verified: number;
};

export type JobsResponse = {
  total: number;
  page: number;
  pages: number;
  jobs: Job[];
};

export type FilterOptions = {
  categories: { category: string; count: number }[];
  locations: string[];
  job_types: string[];
};

export async function apiGet<T>(path: string): Promise<T> {
  const res = await fetch(`${API_URL}${path}`, { cache: "no-store" });
  if (!res.ok) throw new Error(`API error ${res.status}`);
  return res.json();
}

export function formatSalary(min: number | null, max: number | null) {
  if (!min && !max) return "Not disclosed";
  const f = (n: number) => `Rs ${n.toLocaleString()}`;
  if (min && max) return `${f(min)} - ${f(max)}`;
  return f((min || max) as number);
}

export function logoUrl(path: string | null | undefined) {
  if (!path) return null;
  if (path.startsWith("http")) return null; // ignore old external links
  return `${API_URL}/api/logos/${path}`;
}