// Pure request builders shared by the UI and the live contract test, so the test sends exactly what
// the UI sends. Only fields accepted by the backend models are emitted.
import type {
  AuditMode,
  FullAuditResponse,
  LenderTier,
  OfferAuditInput,
  RateType,
  RoomSummary,
} from '../api/types';
import { scrubField } from './scrub';

export interface RunMode {
  /** One-tap sample: always demo_flag=true and never stored. */
  sample: boolean;
  /** User ticked "Contribute anonymously" (only honoured for real offers). */
  contribute: boolean;
}

export function flagsFor(mode: RunMode): Pick<OfferAuditInput, 'store_anonymized' | 'demo_flag'> {
  if (mode.sample) return { store_anonymized: false, demo_flag: true };
  return { store_anonymized: mode.contribute, demo_flag: false };
}

const cleanLender = (name: string | null | undefined, fallback = 'Not specified') => {
  const v = scrubField(name || '').slice(0, 160);
  return v || fallback;
};

const pos = (n: number | null | undefined) => (n != null && Number.isFinite(n) && n > 0 ? n : 0);

// ---------- Mode A: checkout / No-Cost EMI ----------
export interface CheckoutFields {
  cash_price: number | null;
  instant_discount_lost: number | null;
  processing_fee: number | null;
  tenure_months: number | null;
  emi_amount: number | null;
  bank_rate_pct: number | null; // "Interest @ 15% p.a." shown at checkout
  bundled_insurance: number | null;
  lender_name: string;
}

export const CHECKOUT_REQUIRED: (keyof CheckoutFields)[] = ['cash_price', 'tenure_months', 'emi_amount'];

export const SAMPLE_CHECKOUT: CheckoutFields = {
  cash_price: 79900,
  instant_discount_lost: 4000,
  processing_fee: 299,
  tenure_months: 9,
  emi_amount: 8877.78, // 79,900 / 9: EMIs sum to the listed price (true merchant-subvented No-Cost EMI)
  bank_rate_pct: 15,
  bundled_insurance: 0,
  lender_name: 'HDFC Bank',
};

export function missingCheckout(f: CheckoutFields): (keyof CheckoutFields)[] {
  return CHECKOUT_REQUIRED.filter((k) => {
    const v = f[k];
    return v == null || (typeof v === 'number' && !(v > 0));
  });
}

export function buildCheckoutPayload(f: CheckoutFields, mode: RunMode): OfferAuditInput {
  const payload: OfferAuditInput = {
    audit_mode: 'no_cost_emi',
    lender_name: cleanLender(f.lender_name, 'Checkout lender'),
    lender_tier: 'unknown',
    borrower_purpose: 'individual_non_business',
    rate_type: 'fixed',
    principal_or_cash_price: f.cash_price ?? 0,
    instant_discount_lost: pos(f.instant_discount_lost),
    processing_fee: pos(f.processing_fee),
    fee_gst_pct: 18,
    bundled_insurance: pos(f.bundled_insurance),
    tenure_months: Math.round(f.tenure_months ?? 0),
    emi_amount: f.emi_amount ?? 0,
    advertised_rate_pct: 0,
    advertised_rate_basis: 'no_cost_emi',
    emi_interest_gst_pct: 18,
    category: 'ecommerce_nce',
    ...flagsFor(mode),
  };
  if (f.bank_rate_pct != null && f.bank_rate_pct > 0) payload.bank_subvention_interest_rate_pct = f.bank_rate_pct;
  return payload;
}

// ---------- Mode B: KFS / sanction letter ----------
export interface KfsFields {
  lender_name: string;
  lender_tier: LenderTier;
  rate_type: RateType;
  sanction_date: string; // YYYY-MM-DD or ''
  principal: number | null;
  tenure_months: number | null;
  emi_amount: number | null;
  rate_pct: number | null; // annual reducing rate of interest
  processing_fee: number | null;
  foreclosure_fee_pct: number | null;
  cooling_off_days: number | null;
  validity_days: number | null;
  apr_disclosed: boolean;
  amortization_schedule_present: boolean;
  non_compounding_penal_charges: boolean;
  gro_contact_present: boolean;
  prepayment_clause_disclosed: boolean;
}

export const KFS_REQUIRED: (keyof KfsFields)[] = ['principal', 'tenure_months'];

export function missingKfs(f: KfsFields): (keyof KfsFields)[] {
  const miss: (keyof KfsFields)[] = KFS_REQUIRED.filter((k) => !(Number(f[k]) > 0));
  if (!(Number(f.emi_amount) > 0) && !(Number(f.rate_pct) > 0)) miss.push('emi_amount');
  return miss;
}

export const SAMPLE_KFS: KfsFields = {
  lender_name: 'Axis Bank',
  lender_tier: 'major_commercial_bank',
  rate_type: 'floating',
  sanction_date: '2026-03-10',
  principal: 300000,
  tenure_months: 24,
  emi_amount: 14500,
  rate_pct: 14.5,
  processing_fee: 3000,
  foreclosure_fee_pct: 4,
  cooling_off_days: 3,
  validity_days: 3,
  apr_disclosed: true,
  amortization_schedule_present: true,
  non_compounding_penal_charges: true,
  gro_contact_present: true,
  prepayment_clause_disclosed: false,
};

export function buildKfsPayload(f: KfsFields, mode: RunMode): OfferAuditInput {
  const payload: OfferAuditInput = {
    audit_mode: 'kfs_pdf',
    lender_name: cleanLender(f.lender_name),
    lender_tier: f.lender_tier,
    borrower_purpose: 'individual_non_business',
    rate_type: f.rate_type,
    sanction_or_renewal_date: /^\d{4}-\d{2}-\d{2}$/.test(f.sanction_date) ? f.sanction_date : null,
    principal_or_cash_price: f.principal ?? 0,
    processing_fee: pos(f.processing_fee),
    fee_gst_pct: 18,
    tenure_months: Math.round(f.tenure_months ?? 0),
    emi_amount: pos(f.emi_amount),
    advertised_rate_pct: pos(f.rate_pct),
    advertised_rate_basis: 'reducing_annual',
    emi_interest_gst_pct: 0, // loan interest is GST-exempt; only fees attract GST
    foreclosure_fee_pct: Math.min(50, pos(f.foreclosure_fee_pct)),
    kfs_flags: {
      apr_disclosed: f.apr_disclosed,
      amortization_schedule_present: f.amortization_schedule_present,
      cooling_off_days: Math.min(365, Math.max(0, Math.round(f.cooling_off_days ?? 0))),
      kfs_validity_working_days: Math.min(365, Math.max(0, Math.round(f.validity_days ?? 0))),
      non_compounding_penal_charges: f.non_compounding_penal_charges,
      gro_contact_present: f.gro_contact_present,
      prepayment_clause_disclosed: f.prepayment_clause_disclosed,
      unlisted_fee_claimed: false,
    },
    category: 'personal_loan',
    ...flagsFor(mode),
  };
  return payload;
}

// ---------- Mode C: flat-rate converter ----------
export interface FlatFields {
  principal: number | null;
  rate_pct: number | null;
  basis: 'flat_monthly' | 'flat_annual';
  tenure_months: number | null;
  processing_fee: number | null;
  lender_name: string;
}

export const SAMPLE_FLAT: FlatFields = {
  principal: 100000,
  rate_pct: 1.5,
  basis: 'flat_monthly',
  tenure_months: 12,
  processing_fee: 0,
  lender_name: '',
};

export function buildFlatPayload(f: FlatFields, mode: RunMode): OfferAuditInput {
  return {
    audit_mode: 'flat_rate_check',
    lender_name: cleanLender(f.lender_name),
    lender_tier: 'unknown',
    borrower_purpose: 'individual_non_business',
    rate_type: 'fixed',
    principal_or_cash_price: f.principal ?? 0,
    processing_fee: pos(f.processing_fee),
    fee_gst_pct: 18,
    tenure_months: Math.round(f.tenure_months ?? 0),
    advertised_rate_pct: f.rate_pct ?? 0,
    advertised_rate_basis: f.basis,
    emi_interest_gst_pct: 0,
    category: 'flat_rate_loan',
    ...flagsFor(mode),
  };
}

// ---------- Co-buyer room summary (numbers copied verbatim from the API response) ----------
export function buildRoomSummary(
  audit: FullAuditResponse,
  lenderName: string,
  tenure: number | undefined,
  sample: boolean,
  auditMode: AuditMode = 'no_cost_emi',
): RoomSummary {
  return {
    lender_name: cleanLender(lenderName),
    advertised_rate_pct: audit.math.advertised_annual_rate_pct,
    true_effective_apr_pct: audit.math.true_effective_apr_pct,
    hidden_rupee_cost: audit.math.hidden_rupee_cost,
    verdict_level: audit.verdict_level,
    headline_en: audit.headline_en,
    headline_hi: audit.headline_hi,
    kfs_score: audit.rbi_compliance.kfs_score,
    violations_count: audit.rbi_compliance.violations.length,
    prepayment_status: audit.rbi_compliance.prepayment_verdict.status,
    total_paid_with_gst: audit.math.total_paid_with_gst,
    ...(tenure ? { tenure_months: tenure } : {}),
    demo: sample,
    audit_mode: auditMode,
  };
}

/** Ordered list of hidden-cost lines (contract: never add emi_interest_component) per contract: these (and only these) sum to hidden_rupee_cost. */
export const HIDDEN_COST_KEYS = [
  'foregone_instant_discount',
  'processing_fee_incl_gst',
  'emi_excess_over_price',
  'gst_on_emi_interest',
  'bundled_insurance',
  'upfront_other_charges',
] as const;

export type HiddenCostKey = (typeof HIDDEN_COST_KEYS)[number];

export function hiddenCostLines(audit: FullAuditResponse): { key: HiddenCostKey; amount: number }[] {
  const cb = audit.math.cost_breakdown;
  return HIDDEN_COST_KEYS.map((key) => ({ key, amount: Number(cb[key] ?? 0) })).filter((l) => Math.abs(l.amount) >= 0.5); // hide zero lines and paise rounding noise (identity holds within Rs 1)
}
