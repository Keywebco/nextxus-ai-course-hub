import React, { useEffect, useState } from 'react';

const API_URL = process.env.REACT_APP_BACKEND_URL;

/**
 * Small social-proof strip showing how many $3 consultations have been
 * booked recently. Reads from Gumroad sales (our active processor).
 * Falls back silently if the endpoint is unreachable or the count is zero
 * (no fake numbers — DIR-000 Truth Gate).
 */
export default function ConsultationCounter() {
  const [stats, setStats] = useState(null);

  useEffect(() => {
    let cancelled = false;
    fetch(`${API_URL}/api/gumroad/stats`)
      .then((r) => (r.ok ? r.json() : null))
      .then((data) => {
        if (!cancelled) setStats(data);
      })
      .catch(() => {
        /* silent — counter is non-critical */
      });
    return () => {
      cancelled = true;
    };
  }, []);

  if (!stats) return null;
  const week = stats.paid_last_7_days ?? 0;
  const total = stats.paid_total ?? 0;
  if (week === 0 && total === 0) return null;

  return (
    <div
      data-testid="consultation-counter"
      className="mt-6 inline-flex items-center gap-3 px-4 py-2 rounded-full bg-amber-500/10 border border-amber-500/30 text-sm"
    >
      <span className="relative flex h-2 w-2" aria-hidden="true">
        <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-amber-400 opacity-75"></span>
        <span className="relative inline-flex rounded-full h-2 w-2 bg-amber-500"></span>
      </span>
      <span className="text-amber-200">
        {week > 0 ? (
          <>
            <span className="font-bold text-amber-300" data-testid="counter-week">{week}</span>{' '}
            consultation{week === 1 ? '' : 's'} booked this week
          </>
        ) : (
          <>
            <span className="font-bold text-amber-300" data-testid="counter-total">{total}</span>{' '}
            consultations booked to date
          </>
        )}
      </span>
    </div>
  );
}
