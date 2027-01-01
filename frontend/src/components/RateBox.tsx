"use client";
import { useState } from "react";

export default function RateBox({
  onSubmit,
}: {
  onSubmit: (rating: number, review: string) => Promise<void>;
}) {
  const [rating, setRating] = useState(0);
  const [hover, setHover] = useState(0);
  const [review, setReview] = useState("");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  async function submit() {
    if (rating === 0) {
      setError("Please select a star rating.");
      return;
    }
    setBusy(true);
    setError("");
    try {
      await onSubmit(rating, review);
    } catch (e) {
      setError((e as Error).message);
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="mt-4 rounded-xl bg-mist p-4">
      <div className="flex gap-1 text-3xl">
        {[1, 2, 3, 4, 5].map((n) => (
          <button
            key={n}
            type="button"
            onMouseEnter={() => setHover(n)}
            onMouseLeave={() => setHover(0)}
            onClick={() => setRating(n)}
            className={n <= (hover || rating) ? "text-amber-400" : "text-ink/20"}
            aria-label={`${n} star`}
          >
            ★
          </button>
        ))}
      </div>
      <textarea
        value={review}
        onChange={(e) => setReview(e.target.value)}
        maxLength={500}
        rows={3}
        placeholder="Write a short review (optional)"
        className="mt-3 w-full rounded-xl border border-ink/15 bg-white px-4 py-2.5 outline-none focus:border-brand"
      />
      <div className="mt-3 flex items-center gap-4">
        <button
          type="button"
          onClick={submit}
          disabled={busy}
          className="bg-brand-gradient rounded-xl px-6 py-2.5 font-semibold text-white disabled:opacity-60"
        >
          {busy ? "Submitting..." : "Submit rating"}
        </button>
        {error && <span className="text-sm text-red-600">{error}</span>}
      </div>
    </div>
  );
}