// Mirrors backend/forensics/models.py + backend/lambdas/schemas.py (authoritative) and docs/openapi.yaml.
// Request types list ONLY fields the server accepts.

export type AuditMode = 'no_cost_emi' | 'personal_loan' | 'kfs_pdf' | 'flat_rate_check' | 'foreclosure_check';
export type LenderTier =
  | 'major_commercial_bank'
  | 'nbfc_ul'
  | 'sfb'
  | 'rrb'
  | 'nbfc_ml'
  | 'coop_bank'
  | 'aifi'
  | 'tier4_ucb'
  | 'tier3_ucb'
  | 'unknown';
export type BorrowerPurpose = 'individual_non_business' | 'individual_business' | 'mse' | 'corporate' | 'unknown';
export type RateType = 'floating' | 'fixed' | 'unknown';
export type AdvertisedRateBasis = 'no_cost_emi' | 'flat_monthly' | 'flat_annual' | 'reducing_annual';
export type VerdictLevel = 'HIGH_TRAP' | 'CAUTION' | 'FAIR_DISCLOSED';
export type ViolationSeverity = 'HIGH' | 'WARN';
export type PrepaymentStatus = 'ILLEGAL_TO_CHARGE' | 'ALLOWED_IF_DISCLOSED' | 'VERIFY_LOAN_DATE';
export type DlaStatus = 'VERIFIED_IN_CURATED_RBI_LIST' | 'NOT_FOUND_IN_CURATED_TOP150';
export type OcrStatus = 'CONSERVATION_OK' | 'NEEDS_CONFIRM';
export type Decision = 'PAUSE_WAIT' | 'PROCEED_CAREFUL' | 'REJECT_TRAP';

export interface KfsFlags {
  apr_disclosed?: boolean;
  amortization_schedule_present?: boolean;
  cooling_off_days?: number;
  kfs_validity_working_days?: number;
  non_compounding_penal_charges?: boolean;
  gro_contact_present?: boolean;
  prepayment_clause_disclosed?: boolean;
  unlisted_fee_claimed?: boolean;
  is_credit_card_emi?: boolean;
  loan_tenor_days?: number | null;
}

export interface OfferAuditInput {
  audit_mode: AuditMode;
  lender_name: string; // server requires min length 1
  lender_tier?: LenderTier;
  borrower_purpose?: BorrowerPurpose;
  rate_type?: RateType;
  sanction_or_renewal_date?: string | null;
  sanctioned_limit?: number;
  principal_or_cash_price: number;
  instant_discount_lost?: number;
  processing_fee?: number;
  fee_gst_pct?: number;
  bundled_insurance?: number;
  upfront_other_charges?: number;
  tenure_months: number;
  emi_amount?: number;
  advertised_rate_pct?: number;
  advertised_rate_basis?: AdvertisedRateBasis;
  emi_interest_gst_pct?: number;
  bank_subvention_interest_rate_pct?: number | null;
  remaining_principal?: number;
  foreclosure_fee_pct?: number;
  lock_in_months?: number;
  kfs_flags?: KfsFlags;
  store_anonymized: boolean;
  demo_flag: boolean;
  category?: string;
}

export interface MonthlyInstallment {
  month: number;
  opening_principal: number;
  emi_base: number;
  interest_component: number;
  principal_component: number;
  gst_on_interest: number;
  total_monthly_outflow: number;
  closing_principal: number;
}

export interface CostBreakdown {
  foregone_instant_discount: number;
  processing_fee_incl_gst: number;
  /** Informational only: interest embedded in the EMIs. Never add to the hidden cost. */
  emi_interest_component: number;
  gst_on_emi_interest: number;
  bundled_insurance: number;
  upfront_other_charges: number;
  /** Added by backend later; optional for backward compatibility. */
  emi_excess_over_price?: number;
}

export interface MathAuditResult {
  net_disbursed_effective: number;
  total_paid_with_gst: number;
  advertised_rate_pct: number;
  advertised_annual_rate_pct: number;
  true_effective_apr_pct: number;
  nominal_reducing_apr_pct: number;
  apr_gap_pct: number;
  hidden_rupee_cost: number;
  cost_breakdown: CostBreakdown;
  schedule: MonthlyInstallment[];
}

export interface RbiViolation {
  code: string;
  severity: ViolationSeverity;
  rule_cite: string;
  rule_url: string;
  summary_en: string;
  summary_hi: string;
}

export interface PrepaymentVerdict {
  status: PrepaymentStatus;
  rule_cite: string;
  rule_url: string;
  explanation_en: string;
  explanation_hi: string;
  break_even_note: string;
  foreclosure_fee_incl_gst: number;
  net_prepayment_saving_rupees: number | null;
  break_even_month: number | null;
}

export interface DlaEntry {
  app_id: string;
  app_name: string;
  aliases: string[];
  regulated_entity: string;
  re_category: string;
  lsp_name: string;
  gro_name: string;
  gro_email: string;
  gro_phone: string;
  official_url: string;
  source: string;
  verified_on: string;
}

export interface DlaCheckResult {
  status: DlaStatus;
  match_score: number;
  matched_app: DlaEntry | null;
  rbi_direct_check_url: string;
  warning_en: string;
  warning_hi: string;
}

export interface DisputeKit {
  nodal_letter_en: string;
  nodal_letter_hi: string;
  rbi_cms_url: string;
  rb_ios_helpline: string;
  escalation_note: string;
}

export interface FullAuditResponse {
  audit_id: string;
  verdict_level: VerdictLevel;
  headline_en: string;
  headline_hi: string;
  disclaimer_en: string;
  disclaimer_hi: string;
  math: MathAuditResult;
  rbi_compliance: { kfs_score: string; violations: RbiViolation[]; prepayment_verdict: PrepaymentVerdict };
  dla_check: DlaCheckResult;
  voice_script_hi: string;
  dispute_kit: DisputeKit;
}

export interface UploadUrlRequest {
  filename: string;
  content_type: 'image/png' | 'image/jpeg' | 'image/webp';
  content_length?: number;
}
export interface UploadUrlResponse {
  upload_id: string;
  upload_url: string;
  object_key: string;
  expires_in_sec: number;
}

export interface ScreenshotOverrides {
  cash_price?: number | null;
  instant_discount_lost?: number | null;
  emi_amount?: number | null;
  tenure_months?: number | null;
  processing_fee?: number | null;
  fee_gst_pct?: number | null;
  emi_interest_gst_pct?: number | null;
  advertised_rate_pct?: number | null;
  advertised_rate_basis?: AdvertisedRateBasis | null;
  bundled_insurance?: number | null;
  lender_name?: string | null;
  category?: string | null;
}

export interface ScreenshotAuditRequest {
  object_key?: string | null;
  raw_ocr_text?: string | null;
  overrides?: ScreenshotOverrides | null;
  store_anonymized: boolean;
  demo_flag: boolean;
}

export interface ExtractedOfferFields {
  cash_price: number | null;
  instant_discount_lost: number;
  emi_amount: number | null;
  tenure_months: number | null;
  processing_fee: number;
  fee_gst_pct: number;
  emi_interest_gst_pct: number;
  advertised_rate_pct: number;
  advertised_rate_basis?: AdvertisedRateBasis;
  bundled_insurance: number;
  lender_name: string;
}

export interface ScreenshotAuditResponse {
  ocr_status: OcrStatus;
  confidence: number;
  pipeline_source?: string;
  extracted: ExtractedOfferFields;
  suspicious_fields: string[];
  warnings: string[];
  implied_apr_pct?: number | null;
  conservation_passed: boolean;
  audit: FullAuditResponse | null;
}

export interface DlaSearchResponse {
  query: string;
  total_matches: number;
  curated_registry_size?: number;
  registry_note: string;
  rbi_direct_check_url: string;
  matches: DlaEntry[];
}

/** Sanitised verdict card pushed into a co-buyer room (no PII; numbers copied verbatim from the API). */
export interface RoomSummary {
  lender_name: string;
  advertised_rate_pct: number;
  true_effective_apr_pct: number;
  hidden_rupee_cost: number;
  verdict_level: VerdictLevel;
  headline_en: string;
  headline_hi: string;
  kfs_score?: string;
  violations_count?: number;
  prepayment_status?: PrepaymentStatus;
  total_paid_with_gst?: number;
  tenure_months?: number;
  demo?: boolean;
  audit_mode?: AuditMode;
}

export interface CoBuyerCreateRequest {
  audit_id: string;
  sender_label: string;
  summary: RoomSummary;
}

export interface CoBuyerResponseEntry {
  decision: Decision;
  note: string;
  responder_label: string;
  responded_at: string;
}

export interface CoBuyerRoom {
  room_id: string;
  share_path: string;
  expires_at: string;
  created_at?: string;
  updated_at?: string;
  status: 'WAITING_SECOND_OPINION' | 'RESPONDED';
  latest_decision: Decision | null;
  sender_label: string;
  audit_id: string;
  summary: Partial<RoomSummary>;
  responses: CoBuyerResponseEntry[];
}

export interface CoBuyerRespondRequest {
  decision: Decision;
  note: string;
  responder_label: string;
}

export interface CoolingOffRequest {
  audit_id: string;
  lender_name: string;
  disbursed_at: string;
  cooling_off_days: number;
  email?: string | null;
}

export interface CoolingOffResponse {
  audit_id: string;
  lender_name: string;
  rule_cite: string;
  deadline_iso: string;
  reminder_iso: string;
  hours_remaining: number;
  ses_scheduled: boolean;
  schedule_name: string | null;
  ics_filename: string;
  ics_content: string;
}

export interface FairnessCell {
  category: string;
  lender_tier: string;
  sample_count: number;
  suppressed: boolean;
  avg_advertised_rate_pct: number | null;
  avg_true_apr_pct: number | null;
  avg_apr_gap_pct: number | null;
  median_hidden_cost_rupees: number | null;
  kfs_violation_rate_pct: number | null;
}

export interface FairnessSummary {
  total_real_audits: number;
  excluded_demo_audits: number;
  min_cell_size_k_anonymity: number;
  cells: FairnessCell[];
  suppressed_cells_count: number;
  verified_public_examples_count: number;
  generated_at: string;
  methodology_note: string;
}

export interface ApiErrorBody {
  error: { code: string; message: string; request_id: string; details: { field: string; issue: string }[] };
}
