/**
 * Local PII scrubber. SAFETY GUARANTEE: runs entirely in the browser before anything derived from a
 * KFS / sanction letter leaves the device. Masks PAN, Aadhaar (and VID), card/account numbers,
 * Indian phone numbers, e-mail addresses, dates of birth, addresses and obvious personal names.
 *
 * Order matters: longer / more specific identifiers are masked first so that, for example, a
 * 12-digit Aadhaar is never half-matched as a phone number.
 */

export type PiiKind = 'pan' | 'aadhaar' | 'card' | 'account' | 'phone' | 'email' | 'dob' | 'name' | 'address';

export interface ScrubResult {
  text: string;
  counts: Record<PiiKind, number>;
  total: number;
}

export const MASK: Record<PiiKind, string> = {
  pan: '[PAN]',
  aadhaar: '[AADHAAR]',
  card: '[CARD]',
  account: '[ACCOUNT]',
  phone: '[PHONE]',
  email: '[EMAIL]',
  dob: '[DOB]',
  name: '[NAME]',
  address: '[ADDRESS]',
};

const emptyCounts = (): Record<PiiKind, number> => ({
  pan: 0,
  aadhaar: 0,
  card: 0,
  account: 0,
  phone: 0,
  email: 0,
  dob: 0,
  name: 0,
  address: 0,
});

// Name-ish token: Capitalised word or ALL CAPS word, optionally with an initial like "R." or "K".
const NAME_WORD = String.raw`(?:[A-Z][a-zA-Z'’]+|[A-Z]\.?)`;
const NAME_SEQ = String.raw`${NAME_WORD}(?:[ \t]+${NAME_WORD}){0,4}`;

type Rule = { kind: PiiKind; re: RegExp; replace?: (m: string, ...groups: string[]) => string };

const RULES: Rule[] = [
  // E-mail first so the local part is not mistaken for anything else.
  { kind: 'email', re: /[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}/g },
  // Labelled date of birth: "DOB: 12/03/1998", "Date of Birth - 12-Mar-1998".
  {
    kind: 'dob',
    re: /\b(D\.?O\.?B\.?|Date\s+of\s+Birth|Birth\s*Date)(\s*[:\-–]?\s*)(\d{1,2}[\s./-]+(?:\d{1,2}|[A-Za-z]{3,9})[\s./-]+\d{2,4})/gi,
    replace: (_m, label: string, sep: string) => `${label}${sep}${MASK.dob}`,
  },
  // PAN: 5 letters, 4 digits, 1 letter (case-insensitive, also with spaces stripped by OCR).
  { kind: 'pan', re: /(?<![A-Za-z0-9])[A-Za-z]{5}\s?[0-9]{4}\s?[A-Za-z](?![A-Za-z0-9])/g },
  // Card numbers: 16 digits grouped 4-4-4-4 (or contiguous 15-16 digits).
  { kind: 'card', re: /(?<!\d)(?<!\d[,.])\d{4}[ -]\d{4}[ -]\d{4}[ -]\d{4}(?!\d)(?![,.]\d)/g },
  // Aadhaar VID (16 digits) contiguous is handled by account rule; grouped Aadhaar 4-4-4:
  { kind: 'aadhaar', re: /(?<!\d)(?<!\d[,.])\d{4}[ -]\d{4}[ -]\d{4}(?!\d)(?![,.]\d)/g },
  // Contiguous Aadhaar: 12 digits starting 2-9.
  { kind: 'aadhaar', re: /(?<!\d)(?<!\d[,.])[2-9]\d{11}(?!\d)(?![,.]\d)/g },
  // Labelled account / loan / customer / application numbers (alphanumeric references).
  {
    kind: 'account',
    re: /\b((?:Loan\s+)?(?:A\/c|Acc(?:ount)?|Loan|Customer|Cust(?:omer)?\s*ID|Application|App(?:lication)?\s*ID|CIF|LAN|Agreement|Contract|Reference|Ref)\.?\s*(?:No\.?|Number|#|ID)?\s*[:\-–]?\s*)([A-Za-z]{0,6}[-/]?\d[\dA-Za-z/-]{4,24})/gi,
    replace: (_m, label: string) => `${label}${MASK.account}`,
  },
  // Phone: optional +91 / 91 / 0 prefix, 10 digits starting 6-9, allowing spaces/hyphens.
  {
    kind: 'phone',
    re: /(?<!\d)(?<!\d[,.])(?:(?:\+|00)?91[\s-]?|0)?[6-9](?:[ -]?\d){9}(?!\d)(?![,.]\d)/g,
  },
  // Landline with STD code: 0XX-XXXXXXXX
  { kind: 'phone', re: /(?<!\d)(?<!\d[,.])0\d{2,4}[\s-]\d{6,8}(?!\d)(?![,.]\d)/g },
  // Any remaining long bare digit run (9-18 digits) is treated as an account number.
  { kind: 'account', re: /(?<!\d)(?<!\d[,.])\d{9,18}(?!\d)(?![,.]\d)/g },
  // Labelled names: "Name of the Borrower: Ravi Kumar", "Borrower Name - RAVI KUMAR", "Applicant: ..."
  {
    kind: 'name',
    re: new RegExp(
      String.raw`\b((?:Name\s+of\s+(?:the\s+)?(?:Borrower|Co-?\s?Borrower|Applicant|Co-?\s?Applicant|Customer|Guarantor|Nominee|Account\s+Holder)|(?:Borrower|Co-?\s?Borrower|Applicant|Co-?\s?Applicant|Customer|Guarantor|Nominee|Account\s+Holder)(?:'s)?\s+Name|Borrower|Co-?\s?Borrower|Applicant|Co-?\s?Applicant|Guarantor|Nominee)\s*[:\-–]\s*)(${NAME_SEQ})`,
      'g',
    ),
    replace: (_m, label: string) => `${label}${MASK.name}`,
  },
  // Honorifics: Mr. / Mrs. / Ms. / Miss / Shri / Smt. / Kumari / Dr. followed by a name.
  {
    kind: 'name',
    re: new RegExp(String.raw`\b(Mr|Mrs|Ms|Miss|Shri|Shree|Smt|Sri|Kumari|Kum|Dr)(\.?\s+)(${NAME_SEQ})`, 'g'),
    replace: (_m, hon: string, sep: string) => `${hon}${sep}${MASK.name}`,
  },
  // Relations: S/o, D/o, W/o, C/o + name.
  {
    kind: 'name',
    re: new RegExp(String.raw`\b([SDWC]\/[Oo]\.?\s*)(${NAME_SEQ})`, 'g'),
    replace: (_m, rel: string) => `${rel}${MASK.name}`,
  },
  // "Dear Ravi Kumar," salutations.
  {
    kind: 'name',
    re: new RegExp(String.raw`\b(Dear\s+)(?!Sir|Madam|Customer|Borrower)(${NAME_SEQ})`, 'g'),
    replace: (_m, d: string) => `${d}${MASK.name}`,
  },
  // Labelled address: mask the rest of the line.
  {
    kind: 'address',
    re: /\b((?:Residential|Permanent|Communication|Correspondence|Mailing|Current)?\s?Address\s*[:\-–]\s*)([^\n]{4,})/gi,
    replace: (_m, label: string) => `${label}${MASK.address}`,
  },
];

export function scrubText(input: string): ScrubResult {
  const counts = emptyCounts();
  let text = input ?? '';
  for (const rule of RULES) {
    text = text.replace(rule.re, (...args: unknown[]) => {
      const match = args[0] as string;
      // Never re-mask an existing mask token.
      if (/^\[[A-Z]+\]$/.test(match)) return match;
      counts[rule.kind] += 1;
      if (rule.replace) {
        const groups = args.slice(1, -2).map((g) => (typeof g === 'string' ? g : '')) as string[];
        return rule.replace(match, ...groups);
      }
      return MASK[rule.kind];
    });
  }
  const total = Object.values(counts).reduce((a, b) => a + b, 0);
  return { text, counts, total };
}

/** Scrub a short free-text value (e.g. a lender name typed or detected from a PDF). */
export function scrubField(value: string): string {
  return scrubText(value).text.trim();
}

// Mirror of the server's zero-PII guard (backend/lambdas/common.py) so we fail locally, not remotely.
const PAN_RE = /(?<![A-Z0-9])(?!XXXXX)[A-Z]{5}[0-9]{4}[A-Z](?![A-Z0-9])/i;
const AADHAAR_GROUPED_RE = /(?<![0-9a-fA-F-])\d{4}[\s-]\d{4}[\s-]\d{4}(?![0-9a-fA-F-])/;
const AADHAAR_CONTIGUOUS_RE = /(?<![0-9a-fA-F-])[2-9]\d{11}(?![0-9a-fA-F-])/;
const SKIP_KEYS = new Set([
  'audit_id',
  'upload_id',
  'room_id',
  'object_key',
  'disbursed_at',
  'sanction_or_renewal_date',
  'email',
  'created_at',
  'expires_at',
  'updated_at',
]);

/** Returns the JSON paths of string values that still look like an unmasked PAN or Aadhaar. */
export function findUnmaskedPii(value: unknown, path = ''): string[] {
  if (value == null) return [];
  if (typeof value === 'string') {
    const t = value.trim();
    if (!t) return [];
    return PAN_RE.test(t) || AADHAAR_GROUPED_RE.test(t) || AADHAAR_CONTIGUOUS_RE.test(t) ? [path || 'body'] : [];
  }
  if (Array.isArray(value)) return value.flatMap((v, i) => findUnmaskedPii(v, `${path}[${i}]`));
  if (typeof value === 'object') {
    return Object.entries(value as Record<string, unknown>).flatMap(([k, v]) =>
      SKIP_KEYS.has(k) ? [] : findUnmaskedPii(v, path ? `${path}.${k}` : k),
    );
  }
  return [];
}
