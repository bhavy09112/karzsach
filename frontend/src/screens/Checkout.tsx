import { useRef, useState, type FormEvent } from 'react';
import { useNavigate } from 'react-router-dom';
import { api } from '../api/client';
import { humanizeError, type HumanError } from '../api/errors';
import type { ExtractedOfferFields } from '../api/types';
import { Checkbox, ErrorBox, IconCheck, IconAlert, IconUpload, NumberField, Page, Spinner, TextField } from '../components/ui';
import { useLang } from '../i18n/lang';
import type { StringKey } from '../i18n/strings';
import { parseUserNumber } from '../lib/format';
import { buildCheckoutPayload, missingCheckout, SAMPLE_CHECKOUT, type CheckoutFields } from '../lib/payloads';
import { useAudit } from '../state/audit';

type NumKey = Exclude<keyof CheckoutFields, 'lender_name'>;
type Draft = Record<NumKey, string> & { lender_name: string };

const EMPTY: Draft = {
  cash_price: '',
  instant_discount_lost: '',
  processing_fee: '',
  tenure_months: '',
  emi_amount: '',
  bank_rate_pct: '',
  bundled_insurance: '',
  lender_name: '',
};

const toDraft = (f: CheckoutFields): Draft => ({
  cash_price: f.cash_price?.toString() ?? '',
  instant_discount_lost: f.instant_discount_lost?.toString() ?? '',
  processing_fee: f.processing_fee?.toString() ?? '',
  tenure_months: f.tenure_months?.toString() ?? '',
  emi_amount: f.emi_amount?.toString() ?? '',
  bank_rate_pct: f.bank_rate_pct?.toString() ?? '',
  bundled_insurance: f.bundled_insurance?.toString() ?? '',
  lender_name: f.lender_name,
});

const fromDraft = (d: Draft): CheckoutFields => ({
  cash_price: parseUserNumber(d.cash_price),
  instant_discount_lost: parseUserNumber(d.instant_discount_lost),
  processing_fee: parseUserNumber(d.processing_fee),
  tenure_months: parseUserNumber(d.tenure_months),
  emi_amount: parseUserNumber(d.emi_amount),
  bank_rate_pct: parseUserNumber(d.bank_rate_pct),
  bundled_insurance: parseUserNumber(d.bundled_insurance),
  lender_name: d.lender_name,
});

// API field name -> our draft key (screenshot OCR + validation errors)
const API_TO_FIELD: Record<string, keyof Draft> = {
  cash_price: 'cash_price',
  principal_or_cash_price: 'cash_price',
  instant_discount_lost: 'instant_discount_lost',
  processing_fee: 'processing_fee',
  tenure_months: 'tenure_months',
  emi_amount: 'emi_amount',
  bank_subvention_interest_rate_pct: 'bank_rate_pct',
  bundled_insurance: 'bundled_insurance',
  lender_name: 'lender_name',
};

const ACCEPT = ['image/png', 'image/jpeg', 'image/webp'] as const;
const MAX_BYTES = 5 * 1024 * 1024;

export default function Checkout() {
  const { t } = useLang();
  const nav = useNavigate();
  const { setRecord } = useAudit();
  const [draft, setDraft] = useState<Draft>(EMPTY);
  const [sample, setSample] = useState(false);
  const [contribute, setContribute] = useState(false);
  const [busy, setBusy] = useState<null | 'upload' | 'ocr' | 'audit'>(null);
  const [error, setError] = useState<HumanError | null>(null);
  const [invalid, setInvalid] = useState<Set<keyof Draft>>(new Set());
  const [confirm, setConfirm] = useState<Set<keyof Draft>>(new Set());
  const [ocrMsg, setOcrMsg] = useState<null | 'ok' | 'confirm'>(null);
  const fileRef = useRef<HTMLInputElement>(null);

  const label = (k: keyof Draft) => t(`f_${k}` as StringKey);
  const fieldLabel = (apiField: string) => {
    const k = API_TO_FIELD[apiField];
    return k ? label(k) : undefined;
  };

  const set = (k: keyof Draft) => (v: string) => {
    setDraft((d) => ({ ...d, [k]: v }));
    setInvalid((s) => {
      const n = new Set(s);
      n.delete(k);
      return n;
    });
    setConfirm((s) => {
      const n = new Set(s);
      n.delete(k);
      return n;
    });
  };

  async function runAudit(fields: CheckoutFields, isSample: boolean) {
    const missing = missingCheckout(fields);
    if (missing.length) {
      setInvalid(new Set(missing));
      setError({ key: 'err_validation', fields: missing });
      return;
    }
    setBusy('audit');
    setError(null);
    try {
      const payload = buildCheckoutPayload(fields, { sample: isSample, contribute });
      const audit = await api.auditKfs(payload);
      setRecord({ audit, mode: 'no_cost_emi', lenderName: payload.lender_name, tenureMonths: payload.tenure_months, sample: isSample });
      nav('/result');
    } catch (e) {
      const h = humanizeError(e);
      setError(h);
      setInvalid(new Set(h.fields.map((f) => API_TO_FIELD[f]).filter(Boolean)));
    } finally {
      setBusy(null);
    }
  }

  const onSubmit = (e: FormEvent) => {
    e.preventDefault();
    void runAudit(fromDraft(draft), sample);
  };

  const trySample = () => {
    setDraft(toDraft(SAMPLE_CHECKOUT));
    setSample(true);
    setContribute(false);
    setConfirm(new Set());
    setInvalid(new Set());
    setOcrMsg(null);
    void runAudit(SAMPLE_CHECKOUT, true);
  };

  const clearAll = () => {
    setDraft(EMPTY);
    setSample(false);
    setConfirm(new Set());
    setInvalid(new Set());
    setOcrMsg(null);
    setError(null);
  };

  function applyExtracted(x: ExtractedOfferFields) {
    setDraft((d) => ({
      ...d,
      cash_price: x.cash_price != null ? String(x.cash_price) : d.cash_price,
      instant_discount_lost: x.instant_discount_lost ? String(x.instant_discount_lost) : d.instant_discount_lost,
      processing_fee: x.processing_fee ? String(x.processing_fee) : d.processing_fee,
      tenure_months: x.tenure_months != null ? String(x.tenure_months) : d.tenure_months,
      emi_amount: x.emi_amount != null ? String(x.emi_amount) : d.emi_amount,
      bundled_insurance: x.bundled_insurance ? String(x.bundled_insurance) : d.bundled_insurance,
      lender_name: x.lender_name || d.lender_name,
    }));
  }

  async function onFile(file: File | undefined) {
    if (!file) return;
    setError(null);
    setOcrMsg(null);
    if (!ACCEPT.includes(file.type as (typeof ACCEPT)[number])) {
      setError({ key: 'err_bad_image', fields: [] });
      return;
    }
    if (file.size > MAX_BYTES) {
      setError({ key: 'err_too_large', fields: [] });
      return;
    }
    const ext = file.type === 'image/png' ? 'png' : file.type === 'image/webp' ? 'webp' : 'jpg';
    try {
      setBusy('upload');
      // Generic filename: never leak the user's original file name.
      const up = await api.uploadUrl({ filename: `offer.${ext}`, content_type: file.type as (typeof ACCEPT)[number], content_length: file.size });
      await api.putUpload(up.upload_url, file, file.type);
      setBusy('ocr');
      const lender = draft.lender_name.trim();
      const res = await api.auditScreenshot({
        object_key: up.object_key,
        overrides: lender ? { lender_name: lender } : null,
        store_anonymized: false, // the confirmed numbers are audited (and optionally contributed) via /audit-kfs
        demo_flag: sample,
      });
      applyExtracted(res.extracted);
      if (res.ocr_status === 'CONSERVATION_OK' && res.audit) {
        setOcrMsg('ok');
        setConfirm(new Set());
      } else {
        setOcrMsg('confirm');
        const sus = new Set<keyof Draft>((res.suspicious_fields ?? []).map((f) => API_TO_FIELD[f]).filter(Boolean));
        if (sus.size === 0) ['cash_price', 'tenure_months', 'emi_amount'].forEach((k) => sus.add(k as keyof Draft));
        setConfirm(sus);
      }
    } catch (e) {
      setError(humanizeError(e, 'upload'));
    } finally {
      setBusy(null);
      if (fileRef.current) fileRef.current.value = '';
    }
  }

  const num = (k: NumKey, extra: { prefix?: string; suffix?: string; hint?: string; inputMode?: 'numeric' | 'decimal' } = {}) => (
    <NumberField
      label={label(k)}
      value={draft[k]}
      onChange={set(k)}
      invalid={invalid.has(k)}
      highlight={confirm.has(k)}
      highlightText={t('confirmThis')}
      prefix={extra.prefix}
      suffix={extra.suffix}
      hint={extra.hint}
      inputMode={extra.inputMode ?? 'decimal'}
      required={k === 'cash_price' || k === 'tenure_months' || k === 'emi_amount'}
    />
  );

  return (
    <Page title={t('checkoutTitle')}>
      <p className="mt-2 text-ink-soft">{t('checkoutIntro')}</p>

      <div className="mt-5 flex flex-wrap gap-3">
        <button type="button" className="btn-primary flex-1" onClick={trySample} disabled={busy !== null}>
          {t('trySample')}
        </button>
        <label className={`btn-secondary flex-1 cursor-pointer ${busy ? 'pointer-events-none opacity-60' : ''}`}>
          <IconUpload className="h-5 w-5" />
          {t('uploadCta')}
          <input ref={fileRef} type="file" accept={ACCEPT.join(',')} className="sr-only" onChange={(e) => void onFile(e.target.files?.[0])} />
        </label>
      </div>
      <p className="mt-2 text-[14px] text-ink-muted">{t('uploadHint')}</p>

      <div className="min-h-[28px] pt-2" aria-live="polite">
        {busy === 'upload' && <Spinner label={t('uploading')} />}
        {busy === 'ocr' && <Spinner label={t('reading')} />}
        {ocrMsg === 'ok' && (
          <p className="flex items-start gap-2 font-semibold text-fair">
            <IconCheck className="mt-1 h-5 w-5 shrink-0" />
            {t('ocrOk')}
          </p>
        )}
        {ocrMsg === 'confirm' && (
          <p className="flex items-start gap-2 font-semibold text-caution">
            <IconAlert className="mt-1 h-5 w-5 shrink-0" />
            {t('ocrConfirm')}
          </p>
        )}
      </div>

      <form onSubmit={onSubmit} className="card mt-2" noValidate>
        <div className="mb-4 flex items-center justify-between gap-2">
          <h2 className="text-[19px] font-bold">{t('manualTitle')}</h2>
          <button type="button" className="btn-ghost text-[15px]" onClick={clearAll}>
            {t('clear')}
          </button>
        </div>
        {sample && <p className="mb-4 inline-block rounded-full bg-caution-tint px-3 py-1 text-[14px] font-semibold text-caution">{t('sampleBadge')}</p>}

        <div className="grid gap-4 sm:grid-cols-2">
          {num('cash_price', { prefix: '₹', hint: t('f_cash_price_hint') })}
          {num('emi_amount', { prefix: '₹' })}
          {num('tenure_months', { suffix: t('f_tenure_unit'), inputMode: 'numeric' })}
          {num('bank_rate_pct', { suffix: t('perYear'), hint: t('f_bank_rate_pct_hint') })}
          {num('instant_discount_lost', { prefix: '₹', hint: t('f_instant_discount_lost_hint') })}
          {num('processing_fee', { prefix: '₹', hint: t('f_processing_fee_hint') })}
          {num('bundled_insurance', { prefix: '₹' })}
          <TextField label={label('lender_name')} hint={t('f_lender_name_hint')} value={draft.lender_name} onChange={set('lender_name')} maxLength={80} />
        </div>

        <div className="mt-5 border-t border-line pt-4">
          <Checkbox
            label={t('contribute')}
            hint={sample ? t('contributeSampleOff') : t('contributeHint')}
            checked={contribute && !sample}
            disabled={sample}
            onChange={setContribute}
          />
        </div>

        {error && <ErrorBox error={error} fieldLabel={fieldLabel} />}

        <button type="submit" className="btn-primary mt-5 w-full text-[18px]" disabled={busy !== null}>
          {busy === 'audit' ? <Spinner label={t('checking')} /> : t('check')}
        </button>
      </form>
    </Page>
  );
}
