/**
 * Live contract test: exercises every client API call against a running backend using the exact
 * payload builders the UI uses, and checks responses against our TypeScript types at runtime.
 *   VITE_API_BASE=http://localhost:8000 npm run test:live
 * Never sends contribute/store_anonymized=true, so it does not add fake "real" audits to the Index.
 */
import { describe, expect, it } from 'vitest';
import { api, API_BASE, ApiError } from './client';
import { humanizeError } from './errors';
import type { CoBuyerRoom, FullAuditResponse } from './types';
import {
  SAMPLE_CHECKOUT,
  SAMPLE_FLAT,
  SAMPLE_KFS,
  buildCheckoutPayload,
  buildFlatPayload,
  buildKfsPayload,
  buildRoomSummary,
  hiddenCostLines,
} from '../lib/payloads';

type Spec = Record<string, 'string' | 'number' | 'boolean' | 'object' | 'array' | 'nullable-number' | 'nullable-object' | 'nullable-string'>;

function shape(obj: unknown, spec: Spec, where: string) {
  expect(obj, where).toBeTypeOf('object');
  const o = obj as Record<string, unknown>;
  for (const [k, kind] of Object.entries(spec)) {
    const v = o[k];
    const ctx = `${where}.${k}`;
    if (kind === 'array') expect(Array.isArray(v), ctx).toBe(true);
    else if (kind === 'nullable-number') expect(v === null || typeof v === 'number', ctx).toBe(true);
    else if (kind === 'nullable-object') expect(v === null || typeof v === 'object', ctx).toBe(true);
    else if (kind === 'nullable-string') expect(v === null || typeof v === 'string', ctx).toBe(true);
    else expect(typeof v, ctx).toBe(kind);
  }
}

function checkAudit(a: FullAuditResponse, where: string) {
  shape(a, { audit_id: 'string', verdict_level: 'string', headline_en: 'string', headline_hi: 'string', disclaimer_en: 'string', disclaimer_hi: 'string', math: 'object', rbi_compliance: 'object', dla_check: 'object', voice_script_hi: 'string', dispute_kit: 'object' }, where);
  expect(['HIGH_TRAP', 'CAUTION', 'FAIR_DISCLOSED']).toContain(a.verdict_level);
  shape(a.math, { net_disbursed_effective: 'number', total_paid_with_gst: 'number', advertised_rate_pct: 'number', advertised_annual_rate_pct: 'number', true_effective_apr_pct: 'number', nominal_reducing_apr_pct: 'number', apr_gap_pct: 'number', hidden_rupee_cost: 'number', cost_breakdown: 'object', schedule: 'array' }, `${where}.math`);
  shape(a.math.cost_breakdown, { foregone_instant_discount: 'number', processing_fee_incl_gst: 'number', emi_interest_component: 'number', gst_on_emi_interest: 'number', bundled_insurance: 'number', upfront_other_charges: 'number', emi_excess_over_price: 'number' }, `${where}.cost_breakdown`);
  // Contract identity: itemised lines sum to hidden_rupee_cost within Rs 1 (verified here, never computed in the UI).
  const sum = hiddenCostLines(a).reduce((s, l) => s + l.amount, 0);
  expect(Math.abs(sum - a.math.hidden_rupee_cost), `${where} itemisation`).toBeLessThanOrEqual(1);
  if (a.math.schedule.length) shape(a.math.schedule[0], { month: 'number', opening_principal: 'number', emi_base: 'number', interest_component: 'number', principal_component: 'number', gst_on_interest: 'number', total_monthly_outflow: 'number', closing_principal: 'number' }, `${where}.schedule[0]`);
  shape(a.rbi_compliance, { kfs_score: 'string', violations: 'array', prepayment_verdict: 'object' }, `${where}.rbi`);
  for (const v of a.rbi_compliance.violations) shape(v, { code: 'string', severity: 'string', rule_cite: 'string', rule_url: 'string', summary_en: 'string', summary_hi: 'string' }, `${where}.violation`);
  shape(a.rbi_compliance.prepayment_verdict, { status: 'string', rule_cite: 'string', rule_url: 'string', explanation_en: 'string', explanation_hi: 'string', break_even_note: 'string', foreclosure_fee_incl_gst: 'number', net_prepayment_saving_rupees: 'nullable-number', break_even_month: 'nullable-number' }, `${where}.prepay`);
  shape(a.dla_check, { status: 'string', match_score: 'number', matched_app: 'nullable-object', rbi_direct_check_url: 'string', warning_en: 'string', warning_hi: 'string' }, `${where}.dla`);
  shape(a.dispute_kit, { nodal_letter_en: 'string', nodal_letter_hi: 'string', rbi_cms_url: 'string', rb_ios_helpline: 'string', escalation_note: 'string' }, `${where}.dispute`);
}

function checkRoom(r: CoBuyerRoom, where: string) {
  shape(r, { room_id: 'string', share_path: 'string', expires_at: 'string', status: 'string', latest_decision: 'nullable-string', sender_label: 'string', audit_id: 'string', summary: 'object', responses: 'array' }, where);
}

/** Minimal SSE reader on top of fetch (Node has no EventSource): resolves with events seen until `until` matches. */
async function readSse(url: string, until: (ev: string, data: unknown) => boolean, timeoutMs = 8000) {
  const ctrl = new AbortController();
  const timer = setTimeout(() => ctrl.abort(), timeoutMs);
  const events: { event: string; data: unknown }[] = [];
  try {
    const res = await fetch(url, { signal: ctrl.signal, headers: { Accept: 'text/event-stream' } });
    expect(res.headers.get('content-type')).toContain('text/event-stream');
    const reader = res.body!.getReader();
    const dec = new TextDecoder();
    let buf = '';
    for (;;) {
      const { value, done } = await reader.read();
      if (done) break;
      buf += dec.decode(value, { stream: true });
      let idx;
      while ((idx = buf.indexOf('\n\n')) >= 0) {
        const block = buf.slice(0, idx);
        buf = buf.slice(idx + 2);
        const ev = /^event: (.*)$/m.exec(block)?.[1] ?? 'message';
        const data = JSON.parse(/^data: (.*)$/m.exec(block)?.[1] ?? 'null');
        events.push({ event: ev, data });
        if (until(ev, data)) {
          ctrl.abort();
          return events;
        }
      }
    }
  } catch (e) {
    if ((e as Error).name !== 'AbortError') throw e;
  } finally {
    clearTimeout(timer);
  }
  return events;
}

// 1x1 transparent PNG
const PNG = Uint8Array.from(atob('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNkYAAAAAYAAjCB0C8AAAAASUVORK5CYII='), (c) => c.charCodeAt(0));

describe(`live contract against ${API_BASE}`, () => {
  let checkoutAudit: FullAuditResponse;

  it('GET /health', async () => {
    const h = await api.health();
    expect(h.status).toBe('ok');
  });

  it('POST /audit-kfs — checkout sample (demo_flag=true, not stored)', async () => {
    const payload = buildCheckoutPayload(SAMPLE_CHECKOUT, { sample: true, contribute: true });
    expect(payload).toMatchObject({ demo_flag: true, store_anonymized: false, bank_subvention_interest_rate_pct: 15 });
    checkoutAudit = await api.auditKfs(payload);
    checkAudit(checkoutAudit, 'checkout');
    expect(checkoutAudit.math.true_effective_apr_pct).toBeGreaterThan(0);
    console.log('checkout sample:', checkoutAudit.verdict_level, checkoutAudit.math.true_effective_apr_pct, checkoutAudit.math.hidden_rupee_cost, hiddenCostLines(checkoutAudit));
  });

  it('POST /audit-kfs — real-offer flags without contributing', async () => {
    const a = await api.auditKfs(buildCheckoutPayload({ ...SAMPLE_CHECKOUT, bank_rate_pct: null }, { sample: false, contribute: false }));
    checkAudit(a, 'checkout-no-rate');
  });

  it('POST /audit-kfs — KFS sample (floating, sanctioned 2026)', async () => {
    const a = await api.auditKfs(buildKfsPayload(SAMPLE_KFS, { sample: true, contribute: false }));
    checkAudit(a, 'kfs');
    console.log('kfs sample:', a.verdict_level, a.math.true_effective_apr_pct, a.rbi_compliance.prepayment_verdict.status, a.rbi_compliance.violations.map((v) => v.code));
  });

  it('POST /audit-kfs — KFS fixed-rate is exempt from the prepayment ban', async () => {
    const a = await api.auditKfs(buildKfsPayload({ ...SAMPLE_KFS, rate_type: 'fixed' }, { sample: true, contribute: false }));
    checkAudit(a, 'kfs-fixed');
    expect(a.rbi_compliance.prepayment_verdict.status).not.toBe('ILLEGAL_TO_CHARGE');
  });

  it('POST /audit-kfs — flat-rate converter', async () => {
    const a = await api.auditKfs(buildFlatPayload(SAMPLE_FLAT, { sample: true, contribute: false }));
    checkAudit(a, 'flat');
    expect(a.math.advertised_annual_rate_pct).toBe(18);
    console.log('flat 1.5%/mo ->', a.math.true_effective_apr_pct);
  });

  it('422 and PII errors become human messages', async () => {
    try {
      await api.auditKfs(buildCheckoutPayload({ ...SAMPLE_CHECKOUT, tenure_months: 0 }, { sample: true, contribute: false }));
      throw new Error('expected failure');
    } catch (e) {
      expect(e).toBeInstanceOf(ApiError);
      const h = humanizeError(e);
      expect(h.key).toBe('err_validation');
      expect(h.fields).toContain('tenure_months');
    }
    try {
      await api.auditKfs(buildCheckoutPayload({ ...SAMPLE_CHECKOUT, instant_discount_lost: 90000 }, { sample: true, contribute: false }));
      throw new Error('expected failure');
    } catch (e) {
      expect(humanizeError(e).key).toBe('err_net_negative');
    }
    // Local guard blocks raw PAN before the network.
    await expect(api.createRoom({ audit_id: 'ks-x1', sender_label: 'ABCDE1234F', summary: buildRoomSummary(checkoutAudit, 'x', 9, true) })).rejects.toMatchObject({ code: 'PII_BLOCKED_LOCALLY' });
    // Server guard (bypassing the client) also answers with a structured 400 PII_DETECTED.
    const raw = await fetch(`${API_BASE}/audit-kfs`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ ...buildCheckoutPayload(SAMPLE_CHECKOUT, { sample: true, contribute: false }), lender_name: 'ABCDE1234F' }) });
    expect(raw.status).toBe(400);
    expect(((await raw.json()) as { error: { code: string } }).error.code).toBe('PII_DETECTED');
  });

  it('POST /upload-url -> PUT -> POST /audit-screenshot', async () => {
    const up = await api.uploadUrl({ filename: 'offer.png', content_type: 'image/png', content_length: PNG.byteLength });
    shape(up, { upload_id: 'string', upload_url: 'string', object_key: 'string', expires_in_sec: 'number' }, 'upload');
    await api.putUpload(up.upload_url, new Blob([PNG], { type: 'image/png' }), 'image/png');
    const res = await api.auditScreenshot({ object_key: up.object_key, overrides: { lender_name: 'HDFC Bank' }, store_anonymized: false, demo_flag: true });
    shape(res, { ocr_status: 'string', confidence: 'number', extracted: 'object', suspicious_fields: 'array', warnings: 'array', conservation_passed: 'boolean', audit: 'nullable-object' }, 'screenshot');
    expect(['CONSERVATION_OK', 'NEEDS_CONFIRM']).toContain(res.ocr_status);
    console.log('screenshot (no local OCR text):', res.ocr_status, res.suspicious_fields);
  });

  it('PUT of a non-image is rejected with a human message', async () => {
    const up = await api.uploadUrl({ filename: 'offer.png', content_type: 'image/png' });
    await expect(api.putUpload(up.upload_url, new Blob(['not an image'], { type: 'image/png' }), 'image/png')).rejects.toBeInstanceOf(ApiError);
  });

  it('GET /dla/search — hit and honest miss', async () => {
    const hit = await api.dlaSearch('kreditbee');
    shape(hit, { query: 'string', total_matches: 'number', registry_note: 'string', rbi_direct_check_url: 'string', matches: 'array' }, 'dla');
    expect(hit.matches.length).toBeGreaterThan(0);
    shape(hit.matches[0], { app_id: 'string', app_name: 'string', aliases: 'array', regulated_entity: 'string', re_category: 'string', lsp_name: 'string', official_url: 'string', source: 'string', verified_on: 'string' }, 'dla.match');
    const miss = await api.dlaSearch('zzqx nonexistent lender');
    expect(miss.matches).toEqual([]);
    expect(miss.rbi_direct_check_url).toMatch(/^https:\/\/www\.rbi\.org\.in/);
  });

  it('co-buyer room round-trip with SSE push', async () => {
    const created = await api.createRoom({ audit_id: checkoutAudit.audit_id, sender_label: 'Ravi', summary: buildRoomSummary(checkoutAudit, 'HDFC Bank', 9, true) });
    checkRoom(created, 'room.create');
    expect(created.room_id).toMatch(/^[A-Z0-9]{6,12}$/);
    expect(created.summary.true_effective_apr_pct).toBe(checkoutAudit.math.true_effective_apr_pct);

    const got = await api.getRoom(created.room_id.toLowerCase());
    checkRoom(got, 'room.get');

    const t0 = Date.now();
    const ssePromise = readSse(api.roomStreamUrl(created.room_id), (ev) => ev === 'room_updated');
    await new Promise((r) => setTimeout(r, 400));
    const updated = await api.respondRoom(created.room_id, { decision: 'PAUSE_WAIT', note: 'Pay by card and keep the discount', responder_label: 'Papa' });
    checkRoom(updated, 'room.respond');
    expect(updated.latest_decision).toBe('PAUSE_WAIT');

    const events = await ssePromise;
    expect(events[0].event).toBe('room_state');
    const pushed = events.find((e) => e.event === 'room_updated');
    expect(pushed, 'SSE room_updated').toBeTruthy();
    checkRoom(pushed!.data as CoBuyerRoom, 'room.sse');
    expect((pushed!.data as CoBuyerRoom).responses[0].responder_label).toBe('Papa');
    console.log(`SSE push received ${Date.now() - t0} ms after subscribe`);

    const after = await api.getRoom(created.room_id);
    expect(after.responses).toHaveLength(1);
    shape(after.responses[0], { decision: 'string', note: 'string', responder_label: 'string', responded_at: 'string' }, 'room.response');

    await expect(api.getRoom('ZZZZZZ')).rejects.toMatchObject({ status: 404 });
    expect(humanizeError(await api.getRoom('ZZZZZZ').catch((e) => e), 'room').key).toBe('roomNotFound');
  });

  it('POST /cooling-off', async () => {
    const r = await api.coolingOff({ audit_id: checkoutAudit.audit_id, lender_name: 'HDFC Bank', disbursed_at: new Date().toISOString().slice(0, 10), cooling_off_days: 3, email: null });
    shape(r, { audit_id: 'string', lender_name: 'string', rule_cite: 'string', deadline_iso: 'string', reminder_iso: 'string', hours_remaining: 'number', ses_scheduled: 'boolean', schedule_name: 'nullable-string', ics_filename: 'string', ics_content: 'string' }, 'cooling');
    expect(r.ics_content).toContain('BEGIN:VCALENDAR');
    expect(Number.isNaN(new Date(r.deadline_iso).getTime())).toBe(false);
  });

  it('GET /index', async () => {
    const idx = await api.fairnessIndex();
    shape(idx, { total_real_audits: 'number', excluded_demo_audits: 'number', min_cell_size_k_anonymity: 'number', cells: 'array', suppressed_cells_count: 'number', verified_public_examples_count: 'number', generated_at: 'string', methodology_note: 'string' }, 'index');
    for (const c of idx.cells) shape(c, { category: 'string', lender_tier: 'string', sample_count: 'number', suppressed: 'boolean' }, 'index.cell');
    console.log('index:', idx.total_real_audits, 'real,', idx.cells.length, 'cells');
  });

  it('POST /tts/hindi (local only)', async () => {
    const blob = await api.hindiAudio('नमस्ते, यह एक परीक्षण है।');
    expect(blob.size).toBeGreaterThan(0);
    console.log('tts bytes:', blob.size, blob.size < 4000 ? '(silent fallback -> browser speechSynthesis will be used)' : '(real audio)');
  });
});
