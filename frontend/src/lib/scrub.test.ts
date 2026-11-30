import { describe, expect, it } from 'vitest';
import { findUnmaskedPii, scrubField, scrubText } from './scrub';

describe('scrubText — identifiers', () => {
  it('masks PAN in upper and lower case', () => {
    const r = scrubText('PAN: ABCDE1234F and abcde1234f');
    expect(r.text).not.toMatch(/ABCDE1234F/i);
    expect(r.counts.pan).toBe(2);
  });

  it('masks Aadhaar grouped and contiguous', () => {
    const r = scrubText('Aadhaar 2345 6789 0123, alt 2345-6789-0123, raw 234567890123');
    expect(r.text).not.toMatch(/\d{4}[ -]?\d{4}[ -]?\d{4}/);
    expect(r.counts.aadhaar).toBe(3);
  });

  it('masks Indian mobile numbers in common formats', () => {
    const samples = ['+91 98765 43210', '+91-9876543210', '09876543210', '9876543210', '98765-43210', '0091 9876543210'];
    for (const s of samples) {
      const r = scrubText(`Call ${s} now`);
      expect(r.text, s).toBe('Call [PHONE] now');
    }
  });

  it('masks landlines with STD code', () => {
    expect(scrubText('Tel 022-26543210').text).toBe('Tel [PHONE]');
  });

  it('masks card numbers before treating them as Aadhaar', () => {
    const r = scrubText('Card 4111 1111 1111 1111');
    expect(r.text).toBe('Card [CARD]');
    expect(r.counts.card).toBe(1);
    expect(r.counts.aadhaar).toBe(0);
  });

  it('masks labelled and bare account numbers', () => {
    expect(scrubText('Loan Account No: LN-0042318877').text).toBe('Loan Account No: [ACCOUNT]');
    expect(scrubText('A/c No. 50100234567812').text).toMatch(/\[ACCOUNT\]/);
    expect(scrubText('Customer ID: CUST889912').text).toBe('Customer ID: [ACCOUNT]');
    expect(scrubText('ref 123456789012345 end').text).toBe('ref [ACCOUNT] end');
  });

  it('masks e-mail addresses', () => {
    expect(scrubText('mail ravi.kumar99@gmail.com').text).toBe('mail [EMAIL]');
  });

  it('masks labelled date of birth but keeps other dates', () => {
    const r = scrubText('DOB: 12/03/1998. Sanction date: 15/02/2026');
    expect(r.text).toContain('DOB: [DOB]');
    expect(r.text).toContain('15/02/2026');
  });

  it('masks labelled addresses to end of line', () => {
    const r = scrubText('Address: 12 MG Road, Pune 411001\nLoan amount: 2,00,000');
    expect(r.text).toBe('Address: [ADDRESS]\nLoan amount: 2,00,000');
  });
});

describe('scrubText — names', () => {
  it('masks labelled borrower names', () => {
    expect(scrubText('Name of the Borrower: Ravi Kumar Sharma').text).toBe('Name of the Borrower: [NAME]');
    expect(scrubText('Borrower Name - PRIYA NAIR').text).toBe('Borrower Name - [NAME]');
    expect(scrubText('Co-Applicant: Sunita Devi').text).toBe('Co-Applicant: [NAME]');
  });

  it('masks honorific names and relations', () => {
    expect(scrubText('Mr. Anil K. Verma').text).toBe('Mr. [NAME]');
    expect(scrubText('Smt Lakshmi Iyer').text).toBe('Smt [NAME]');
    expect(scrubText('S/o Mohan Lal').text).toBe('S/o [NAME]');
    expect(scrubText('Dear Rahul Gupta,').text).toBe('Dear [NAME],');
  });

  it('does not mask generic salutations', () => {
    expect(scrubText('Dear Customer,').text).toBe('Dear Customer,');
  });
});

describe('scrubText — keeps the financial figures intact', () => {
  const kfs = [
    'Loan amount: Rs. 3,00,000',
    'Annual Percentage Rate (APR): 16.25%',
    'Rate of interest 14.5% p.a. (Floating)',
    'Tenure: 24 months',
    'EMI: ₹14,500',
    'Processing fee: ₹3,540 (incl. GST)',
    'Foreclosure charges: 4% of outstanding principal',
    'Cooling-off / look-up period: 3 days',
    'Sanctioned on 10/03/2026',
  ].join('\n');

  it('changes nothing in a PII-free KFS', () => {
    const r = scrubText(kfs);
    expect(r.text).toBe(kfs);
    expect(r.total).toBe(0);
  });

  it('scrubs a realistic mixed document and leaves numbers usable', () => {
    const doc = `Name of the Borrower: Ravi Kumar\nPAN: ABCDE1234F\nMobile: +91 98765 43210\nAadhaar: 2345 6789 0123\n${kfs}`;
    const r = scrubText(doc);
    expect(r.text).not.toMatch(/Ravi|ABCDE1234F|98765|2345 6789/);
    expect(r.text).toContain('Rs. 3,00,000');
    expect(r.text).toContain('16.25%');
    expect(r.counts).toMatchObject({ name: 1, pan: 1, phone: 1, aadhaar: 1 });
    expect(findUnmaskedPii({ t: r.text })).toEqual([]);
  });

  it('is idempotent', () => {
    const once = scrubText('PAN ABCDE1234F phone 9876543210').text;
    expect(scrubText(once).text).toBe(once);
  });

  it('scrubField trims and masks', () => {
    expect(scrubField('  HDFC Bank ABCDE1234F ')).toBe('HDFC Bank [PAN]');
  });
});

describe('findUnmaskedPii (mirror of server guard)', () => {
  it('flags nested PAN/Aadhaar and skips id keys', () => {
    expect(findUnmaskedPii({ lender_name: 'X ABCDE1234F', kfs_flags: { note: '2345 6789 0123' } })).toEqual([
      'lender_name',
      'kfs_flags.note',
    ]);
    expect(findUnmaskedPii({ audit_id: 'ABCDE1234F', principal_or_cash_price: 79900 })).toEqual([]);
  });
});
