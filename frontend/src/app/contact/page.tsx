export default function ContactPage() {
  return (
    <div className="mx-auto max-w-2xl px-4 py-20 text-center">
      <h1 className="text-4xl font-bold">
        Contact <span className="text-gradient">us</span>
      </h1>
      <p className="mt-4 text-ink/70">
        Have a question or feedback? Send us an email and we will get back to you.
      </p>
      <a
        href="mailto:support@jobportal.example"
        className="bg-brand-gradient mt-8 inline-block rounded-full px-8 py-3 font-semibold text-white"
      >
        support@jobportal.example
      </a>
    </div>
  );
}