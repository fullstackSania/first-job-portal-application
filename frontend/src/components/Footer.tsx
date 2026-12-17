import Link from "next/link";

export default function Footer() {
  return (
    <footer className="bg-ink text-white">
      <div className="h-1 bg-brand-gradient" />
      <div className="mx-auto grid max-w-7xl gap-8 px-4 py-12 md:grid-cols-4">
        <div>
          <h3 className="text-2xl font-bold">
            Job<span className="text-lilac">Portal</span>
          </h3>
          <p className="mt-3 text-sm text-white/70">
            Connecting job seekers with employers across Pakistan.
          </p>
        </div>

        <div>
          <h4 className="mb-3 font-semibold text-sky">Job Seekers</h4>
          <ul className="space-y-2 text-sm text-white/80">
            <li><Link href="/jobs">Browse Jobs</Link></li>
            <li><Link href="/signup">Create Account</Link></li>
            <li><Link href="/login">Login</Link></li>
          </ul>
        </div>

        <div>
          <h4 className="mb-3 font-semibold text-sky">Employers</h4>
          <ul className="space-y-2 text-sm text-white/80">
            <li><Link href="/signup">Post a Job</Link></li>
            <li><Link href="/companies">Companies</Link></li>
          </ul>
        </div>

        <div>
          <h4 className="mb-3 font-semibold text-sky">Company</h4>
          <ul className="space-y-2 text-sm text-white/80">
            <li><Link href="/about">About</Link></li>
            <li><Link href="/contact">Contact</Link></li>
          </ul>
        </div>
      </div>
      <div className="border-t border-white/10 py-4 text-center text-sm text-white/60">
        © 2026 JobPortal. All rights reserved.
      </div>
    </footer>
  );
}