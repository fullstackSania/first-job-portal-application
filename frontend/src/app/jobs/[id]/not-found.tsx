import Link from "next/link";

export default function NotFound() {
  return (
    <div className="px-4 py-24 text-center">
      <h1 className="text-4xl font-bold">Job nahi mili</h1>
      <p className="mt-3 text-ink/60">Ye job shayad band ho chuki hai.</p>
      <Link href="/jobs" className="mt-6 inline-block text-brand">
        ← Back to jobs
      </Link>
    </div>
  );
}