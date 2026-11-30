// Formatting ONLY: no arithmetic on money values. All figures come from the API.

/** Indian digit grouping: 123456.78 -> "₹1,23,456.78"; whole rupees drop the paise. */
export function formatINR(value: number | null | undefined, opts: { paise?: boolean } = {}): string {
  if (value == null || !Number.isFinite(value)) return '—';
  const showPaise = opts.paise ?? !Number.isInteger(value);
  const neg = value < 0;
  const fixed = Math.abs(value).toFixed(showPaise ? 2 : 0);
  const [intPart, dec] = fixed.split('.');
  return `${neg ? '−' : ''}₹${groupIndian(intPart)}${dec ? `.${dec}` : ''}`;
}

export function groupIndian(intDigits: string): string {
  if (intDigits.length <= 3) return intDigits;
  const last3 = intDigits.slice(-3);
  const rest = intDigits.slice(0, -3).replace(/\B(?=(\d{2})+(?!\d))/g, ',');
  return `${rest},${last3}`;
}

/** "15.62" -> "15.62%" ; trims trailing zeros ("0.0" -> "0%"). */
export function formatPct(value: number | null | undefined, digits = 2): string {
  if (value == null || !Number.isFinite(value)) return '—';
  const s = value.toFixed(digits).replace(/\.?0+$/, '');
  return `${s}%`;
}

export function formatDateTime(iso: string, lang: 'en' | 'hi'): string {
  const d = new Date(iso);
  if (Number.isNaN(d.getTime())) return iso;
  return d.toLocaleString(lang === 'hi' ? 'hi-IN' : 'en-IN', {
    day: 'numeric',
    month: 'short',
    year: 'numeric',
    hour: 'numeric',
    minute: '2-digit',
    timeZone: 'Asia/Kolkata',
  });
}

/** Parse a user-typed number ("79,900", "₹ 8,878.50") into a number, or null. */
export function parseUserNumber(raw: string): number | null {
  const cleaned = raw.replace(/[₹,\s]/g, '');
  if (cleaned === '') return null;
  if (!/^\d*\.?\d*$/.test(cleaned)) return null;
  const n = Number(cleaned);
  return Number.isFinite(n) ? n : null;
}

/** Splits a duration in ms into d/h/m/s for the countdown (time, not money). */
export function splitDuration(ms: number): { d: number; h: number; m: number; s: number } {
  const total = Math.max(0, Math.floor(ms / 1000));
  return { d: Math.floor(total / 86400), h: Math.floor((total % 86400) / 3600), m: Math.floor((total % 3600) / 60), s: total % 60 };
}

/** Truncate Hindi/English text to <= max chars at a sentence boundary (for the 500-char TTS limit). */
export function truncateAtSentence(text: string, max = 480): string {
  if (text.length <= max) return text;
  const cut = text.slice(0, max);
  const idx = Math.max(cut.lastIndexOf('।'), cut.lastIndexOf('. '), cut.lastIndexOf('!'));
  return idx > max * 0.4 ? cut.slice(0, idx + 1) : cut;
}

export function normaliseRoomCode(raw: string): string {
  return raw.replace(/[^A-Za-z0-9]/g, '').toUpperCase().slice(0, 12);
}
