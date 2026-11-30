/**
 * Deterministic, keyword/regex-based detection of key figures and RBI KFS disclosure flags from
 * ALREADY-SCRUBBED KFS / sanction letter text. Never computes money: it only reads numbers that are
 * printed in the document. Every detected value is shown to the user as an editable field.
 */
import type { RateType } from '../api/types';

export interface KfsDetected {
  principal: number | null;
  tenureMonths: number | null;
  emi: number | null;
  ratePct: number | null; // annual rate of interest as printed
  aprPct: number | null; // APR printed in the KFS (for display / reconciliation)
  processingFee: number | null;
  foreclosurePct: number | null;
  coolingOffDays: number | null;
  validityDays: number | null;
  rateType: RateType;
  sanctionDate: string | null; // YYYY-MM-DD
  lenderName: string | null;
  flags: {
    apr_disclosed: boolean;
    amortization_schedule_present: boolean;
    non_compounding_penal_charges: boolean;
    gro_contact_present: boolean;
    prepayment_clause_disclosed: boolean;
  };
  /** Which fields were found in the text (for "detected" badges). */
  found: string[];
}

/** Parse an Indian-formatted amount like "3,00,000", "₹ 14,500.50", "Rs.3540/-". */
export function parseAmount(raw: string): number | null {
  const cleaned = raw.replace(/[₹,\s]/g, '').replace(/^(?:rs\.?|inr)/i, '').replace(/\/-$/, '');
  if (!/^\d+(?:\.\d+)?$/.test(cleaned)) return null;
  const n = Number(cleaned);
  return Number.isFinite(n) ? n : null;
}

const AMOUNT = String.raw`(?:₹|Rs\.?|INR)?\s*([0-9][0-9,]*(?:\.\d{1,2})?)\s*(?:\/-)?\s*(lakhs?|lacs?|crores?)?`;
const GAP = String.raw`[^\n\d₹]{0,60}?`;

function firstAmount(text: string, labels: string[]): number | null {
  for (const label of labels) {
    const re = new RegExp(`${label}${GAP}${AMOUNT}`, 'i');
    const m = re.exec(text);
    if (m) {
      const base = parseAmount(m[1]);
      if (base == null) continue;
      const unit = (m[2] || '').toLowerCase();
      if (unit.startsWith('lak') || unit.startsWith('lac')) return Math.round(base * 100000);
      if (unit.startsWith('crore')) return Math.round(base * 10000000);
      return base;
    }
  }
  return null;
}

function firstPct(text: string, labels: string[]): number | null {
  for (const label of labels) {
    const re = new RegExp(`${label}[^\\n%]{0,60}?(\\d{1,3}(?:\\.\\d{1,3})?)\\s*%`, 'i');
    const m = re.exec(text);
    if (m) {
      const n = Number(m[1]);
      if (Number.isFinite(n) && n <= 100) return n;
    }
  }
  return null;
}

const MONTHS: Record<string, number> = {
  jan: 1, feb: 2, mar: 3, apr: 4, may: 5, jun: 6, jul: 7, aug: 8, sep: 9, oct: 10, nov: 11, dec: 12,
};

export function toIsoDate(raw: string): string | null {
  let m = /(\d{4})-(\d{1,2})-(\d{1,2})/.exec(raw);
  if (m) return fmt(+m[1], +m[2], +m[3]);
  m = /(\d{1,2})[./-](\d{1,2})[./-](\d{4})/.exec(raw);
  if (m) return fmt(+m[3], +m[2], +m[1]); // Indian dd/mm/yyyy
  m = /(\d{1,2})[\s-]*([A-Za-z]{3})[A-Za-z]*[\s,-]*(\d{4})/.exec(raw);
  if (m && MONTHS[m[2].toLowerCase()]) return fmt(+m[3], MONTHS[m[2].toLowerCase()], +m[1]);
  return null;
}

function fmt(y: number, mo: number, d: number): string | null {
  if (mo < 1 || mo > 12 || d < 1 || d > 31 || y < 1990 || y > 2100) return null;
  return `${y}-${String(mo).padStart(2, '0')}-${String(d).padStart(2, '0')}`;
}

const DATE_TOKEN = String.raw`(\d{4}-\d{1,2}-\d{1,2}|\d{1,2}[./-]\d{1,2}[./-]\d{4}|\d{1,2}[\s-]*[A-Za-z]{3,9}[\s,-]*\d{4})`;

const KNOWN_LENDERS = [
  'HDFC Bank', 'ICICI Bank', 'State Bank of India', 'SBI', 'Axis Bank', 'Kotak Mahindra Bank', 'IDFC FIRST Bank',
  'Bajaj Finance', 'Bajaj Finserv', 'Tata Capital', 'Aditya Birla', 'Fullerton', 'L&T Finance', 'Muthoot',
  'Hero FinCorp', 'IndusInd Bank', 'Yes Bank', 'Punjab National Bank', 'Bank of Baroda', 'Canara Bank',
  'Union Bank', 'KreditBee', 'Navi', 'MoneyView', 'Money View', 'Fibe', 'PaySense', 'CASHe', 'mPokket',
  'Home Credit', 'Poonawalla', 'Piramal', 'Shriram', 'AU Small Finance Bank', 'Ujjivan', 'Equitas',
];

export function detectLender(text: string): string | null {
  const labelled = /(?:Name\s+of\s+the\s+(?:Regulated\s+Entity|RE|Lender|Bank|NBFC)|Lender(?:'s)?\s+Name)\s*[:\-–]\s*([^\n]{2,80})/i.exec(text);
  if (labelled) {
    const v = labelled[1].trim().replace(/\s{2,}.*/, '');
    if (v && !/\[[A-Z]+\]/.test(v)) return v.slice(0, 80);
  }
  const lower = text.toLowerCase();
  let best: { name: string; idx: number } | null = null;
  for (const name of KNOWN_LENDERS) {
    const idx = lower.indexOf(name.toLowerCase());
    if (idx >= 0 && (!best || idx < best.idx)) best = { name, idx };
  }
  return best?.name ?? null;
}

export function detectKfs(text: string): KfsDetected {
  const t = text.replace(/\r/g, '');
  const found: string[] = [];
  const mark = <T>(k: string, v: T | null): T | null => {
    if (v != null) found.push(k);
    return v;
  };

  const principal = mark(
    'principal',
    firstAmount(t, [
      'Sanctioned\\s+(?:Loan\\s+)?Amount',
      'Loan\\s+Amount',
      'Amount\\s+of\\s+(?:the\\s+)?Loan',
      'Amount\\s+Sanctioned',
      'Principal(?:\\s+Amount)?',
      'Amount\\s+Financed',
    ]),
  );

  let tenureMonths: number | null = null;
  const ten = /(?:Tenure|Term|Loan\s+Period|Repayment\s+Period)[^\n\d]{0,40}?(\d{1,3})\s*(months?|mths?|years?|yrs?)/i.exec(t);
  if (ten) {
    const n = Number(ten[1]);
    tenureMonths = /^y/i.test(ten[2]) ? n * 12 : n;
  } else {
    const inst = /(?:Number|No\.?)\s+of\s+(?:EMIs?|Instal(?:l)?ments?)[^\n\d]{0,30}?(\d{1,3})/i.exec(t);
    if (inst) tenureMonths = Number(inst[1]);
  }
  if (tenureMonths != null && (tenureMonths < 1 || tenureMonths > 480)) tenureMonths = null;
  mark('tenure', tenureMonths);

  const emi = mark(
    'emi',
    firstAmount(t, ['(?:Monthly\\s+)?EMI(?:\\s+Amount)?', 'Equated\\s+Monthly\\s+Instal(?:l)?ment', 'Instal(?:l)?ment\\s+Amount']),
  );

  const aprPct = mark('apr', firstPct(t, ['Annual\\s+Percentage\\s+Rate', '\\bAPR\\b']));
  const ratePct = mark(
    'rate',
    firstPct(t, ['Rate\\s+of\\s+Interest', 'Interest\\s+Rate', 'ROI\\b']),
  );

  const processingFee = mark(
    'processingFee',
    firstAmount(t, ['Processing\\s+(?:Fee|Fees|Charges?)', 'Login\\s+Fee']),
  );

  const foreclosurePct = mark(
    'foreclosure',
    firstPct(t, ['Fore-?closure\\s+(?:Charges?|Fee)', 'Pre-?payment\\s+(?:Charges?|Penalty|Fee)', 'Part[-\\s]prepayment']),
  );

  let coolingOffDays: number | null = null;
  const cool = /(?:Cooling[-\s]?off|Look[-\s]?up)[^\n\d]{0,60}?(\d{1,2})\s*days?/i.exec(t);
  if (cool) coolingOffDays = Number(cool[1]);
  mark('coolingOff', coolingOffDays);

  let validityDays: number | null = null;
  const val = /(?:Validity|valid\s+for)[^\n\d]{0,60}?(\d{1,2})\s*(?:working\s+)?days?/i.exec(t);
  if (val) validityDays = Number(val[1]);
  mark('validity', validityDays);

  let rateType: RateType = 'unknown';
  const hasFloating = /\bfloating\b|repo[-\s]?linked|\bEBLR\b|\bMCLR\b|external\s+benchmark/i.test(t);
  const hasFixed = /\bfixed\s+(?:rate|interest|ROI)|\b(?:rate|interest)\s*(?:type)?\s*[:\-–]?\s*fixed\b/i.test(t);
  if (hasFloating && !hasFixed) rateType = 'floating';
  else if (hasFixed && !hasFloating) rateType = 'fixed';
  if (rateType !== 'unknown') found.push('rateType');

  let sanctionDate: string | null = null;
  const sd = new RegExp(`(?:Sanction(?:ed)?\\s+(?:on|date|Date)|Date\\s+of\\s+Sanction|Disbursal\\s+Date|Date\\s+of\\s+(?:Disbursement|Agreement)|Dated?)\\s*[:\\-–]?\\s*${DATE_TOKEN}`, 'i').exec(t);
  if (sd) sanctionDate = toIsoDate(sd[1]);
  mark('sanctionDate', sanctionDate);

  const lenderName = mark('lender', detectLender(t));

  const flags = {
    apr_disclosed: aprPct != null || /Annual\s+Percentage\s+Rate/i.test(t),
    amortization_schedule_present: /amorti[sz]ation|repayment\s+schedule/i.test(t),
    non_compounding_penal_charges: /penal\s+charges?/i.test(t) && !/compound(?:ed|ing)\s+(?:monthly|on)\b(?!.*not)/i.test(t),
    gro_contact_present: /grievance\s+redress(?:al)?\s+officer|\bGRO\b|nodal\s+officer/i.test(t),
    prepayment_clause_disclosed: /fore-?closure|pre-?payment/i.test(t),
  };

  return {
    principal,
    tenureMonths,
    emi,
    ratePct,
    aprPct,
    processingFee,
    foreclosurePct,
    coolingOffDays,
    validityDays,
    rateType,
    sanctionDate,
    lenderName,
    flags,
    found,
  };
}

/** Too little text to be a real (non-scanned) KFS. */
export function looksScanned(text: string): boolean {
  return text.replace(/\s+/g, '').length < 80;
}
