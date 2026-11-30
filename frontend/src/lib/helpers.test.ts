import { describe, expect, it } from 'vitest';
import { formatINR, formatPct, groupIndian, normaliseRoomCode, parseUserNumber, splitDuration, truncateAtSentence } from './format';
import { detectKfs, looksScanned, parseAmount, toIsoDate } from './kfsParse';
import {
  SAMPLE_CHECKOUT,
  buildCheckoutPayload,
  buildFlatPayload,
  buildKfsPayload,
  flagsFor,
  hiddenCostLines,
  missingCheckout,
  SAMPLE_KFS,
  SAMPLE_FLAT,
} from './payloads';
import type { FullAuditResponse } from '../api/types';

describe('format', () => {
  it('groups digits the Indian way', () => {
    expect(groupIndian('123456')).toBe('1,23,456');
    expect(groupIndian('12345678')).toBe('1,23,45,678');
    expect(formatINR(123456)).toBe('₹1,23,456');
    expect(formatINR(5212.01)).toBe('₹5,212.01');
    expect(formatINR(999)).toBe('₹999');
    expect(formatINR(null)).toBe('—');
  });
  it('formats percentages', () => {
    expect(formatPct(15.62)).toBe('15.62%');
    expect(formatPct(0)).toBe('0%');
    expect(formatPct(30.1)).toBe('30.1%');
  });
  it('parses typed numbers', () => {
    expect(parseUserNumber('79,900')).toBe(79900);
    expect(parseUserNumber('₹ 8,878.50')).toBe(8878.5);
    expect(parseUserNumber('')).toBeNull();
    expect(parseUserNumber('abc')).toBeNull();
  });
  it('splits durations and normalises codes', () => {
    expect(splitDuration(90061000)).toEqual({ d: 1, h: 1, m: 1, s: 1 });
    expect(normaliseRoomCode(' a7k-9m2 ')).toBe('A7K9M2');
  });
  it('truncates at a Hindi sentence boundary', () => {
    const s = 'पहला वाक्य है।'.repeat(60);
    const out = truncateAtSentence(s, 100);
    expect(out.length).toBeLessThanOrEqual(100);
    expect(out.endsWith('।')).toBe(true);
  });
});

describe('kfsParse', () => {
  const kfs = `Key Facts Statement
Name of the Regulated Entity: Axis Bank Ltd
Sanctioned Loan Amount: Rs. 3,00,000
Loan Tenure: 24 months
EMI Amount: ₹14,500
Rate of Interest: 14.5% p.a. (Floating, repo-linked)
Annual Percentage Rate (APR): 16.9%
Processing Fee: ₹3,540 incl. GST
Foreclosure charges: 4% of principal outstanding
Cooling-off / look-up period: 3 days
This KFS is valid for 3 working days
Penal charges are not compounded.
Grievance Redressal Officer: [NAME], [EMAIL]
Repayment schedule annexed.
Date of Sanction: 10/03/2026`;

  it('detects key figures and flags', () => {
    const d = detectKfs(kfs);
    expect(d.principal).toBe(300000);
    expect(d.tenureMonths).toBe(24);
    expect(d.emi).toBe(14500);
    expect(d.ratePct).toBe(14.5);
    expect(d.aprPct).toBe(16.9);
    expect(d.processingFee).toBe(3540);
    expect(d.foreclosurePct).toBe(4);
    expect(d.coolingOffDays).toBe(3);
    expect(d.validityDays).toBe(3);
    expect(d.rateType).toBe('floating');
    expect(d.sanctionDate).toBe('2026-03-10');
    expect(d.lenderName).toBe('Axis Bank Ltd');
    expect(d.flags).toEqual({
      apr_disclosed: true,
      amortization_schedule_present: true,
      non_compounding_penal_charges: true,
      gro_contact_present: true,
      prepayment_clause_disclosed: true,
    });
  });

  it('understands lakh units, years and fixed rates', () => {
    const d = detectKfs('Loan Amount: 2.5 lakh\nTenure: 3 years\nInterest rate (fixed rate): 12%');
    expect(d.principal).toBe(250000);
    expect(d.tenureMonths).toBe(36);
    expect(d.rateType).toBe('fixed');
  });

  it('returns nulls on empty text and flags scanned PDFs', () => {
    const d = detectKfs('');
    expect(d.principal).toBeNull();
    expect(d.found).toEqual([]);
    expect(looksScanned('   \n  ')).toBe(true);
    expect(looksScanned(kfs)).toBe(false);
  });

  it('parses amounts and dates', () => {
    expect(parseAmount('Rs.3,540/-')).toBe(3540);
    expect(toIsoDate('15-Feb-2026')).toBe('2026-02-15');
    expect(toIsoDate('2026-02-15')).toBe('2026-02-15');
    expect(toIsoDate('32/13/2026')).toBeNull();
  });
});

describe('payload builders', () => {
  it('sample runs are always demo and never stored', () => {
    expect(flagsFor({ sample: true, contribute: true })).toEqual({ store_anonymized: false, demo_flag: true });
    expect(flagsFor({ sample: false, contribute: true })).toEqual({ store_anonymized: true, demo_flag: false });
    expect(flagsFor({ sample: false, contribute: false })).toEqual({ store_anonymized: false, demo_flag: false });
  });

  it('maps the checkout bank rate to bank_subvention_interest_rate_pct', () => {
    const p = buildCheckoutPayload(SAMPLE_CHECKOUT, { sample: true, contribute: false });
    expect(p.bank_subvention_interest_rate_pct).toBe(15);
    expect(p.audit_mode).toBe('no_cost_emi');
    expect(p.demo_flag).toBe(true);
    const noRate = buildCheckoutPayload({ ...SAMPLE_CHECKOUT, bank_rate_pct: null }, { sample: false, contribute: false });
    expect('bank_subvention_interest_rate_pct' in noRate).toBe(false);
  });

  it('scrubs PII out of the lender name', () => {
    const p = buildCheckoutPayload({ ...SAMPLE_CHECKOUT, lender_name: 'Bank ABCDE1234F' }, { sample: false, contribute: false });
    expect(p.lender_name).toBe('Bank [PAN]');
  });

  it('reports missing required checkout fields', () => {
    expect(missingCheckout({ ...SAMPLE_CHECKOUT, emi_amount: null, tenure_months: 0 })).toEqual(['tenure_months', 'emi_amount']);
  });

  it('builds KFS and flat-rate payloads', () => {
    const k = buildKfsPayload(SAMPLE_KFS, { sample: false, contribute: true });
    expect(k).toMatchObject({ audit_mode: 'kfs_pdf', rate_type: 'floating', sanction_or_renewal_date: '2026-03-10', store_anonymized: true, demo_flag: false });
    const f = buildFlatPayload(SAMPLE_FLAT, { sample: true, contribute: false });
    expect(f).toMatchObject({ audit_mode: 'flat_rate_check', advertised_rate_basis: 'flat_monthly', advertised_rate_pct: 1.5 });
    expect(f.emi_amount).toBeUndefined();
  });

  it('itemises only the contract hidden-cost lines and drops zeros', () => {
    const audit = {
      math: {
        cost_breakdown: {
          foregone_instant_discount: 4000,
          processing_fee_incl_gst: 352.82,
          emi_interest_component: 4773.18,
          gst_on_emi_interest: 859.17,
          bundled_insurance: 0,
          upfront_other_charges: 0,
          emi_excess_over_price: 0,
        },
      },
    } as unknown as FullAuditResponse;
    expect(hiddenCostLines(audit).map((l) => l.key)).toEqual(['foregone_instant_discount', 'processing_fee_incl_gst', 'gst_on_emi_interest']);
  });
});
