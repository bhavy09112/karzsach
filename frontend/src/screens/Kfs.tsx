import { useRef, useState, type FormEvent } from 'react';
import { useNavigate } from 'react-router-dom';
import { api } from '../api/client';
import { humanizeError, type HumanError } from '../api/errors';
import type { LenderTier, RateType } from '../api/types';
import { Checkbox, ErrorBox, IconAlert, IconDoc, IconLock, IconShield, NumberField, Page, Spinner, TextField } from '../components/ui';
import { useLang } from '../i18n/lang';
import type { StringKey } from '../i18n/strings';
import { formatPct, parseUserNumber } from '../lib/format';
import { detectKfs, looksScanned } from '../lib/kfsParse';
import { buildKfsPayload, missingKfs, SAMPLE_KFS, type KfsFields } from '../lib/payloads';
import { scrubField, scrubText, type PiiKind, type ScrubResult } from '../lib/scrub';
import { useAudit } from '../state/audit';

type NumKey = 'principal' | 'tenure_months' | 'emi_amount' | 'rate_pct' | 'processing_fee' | 'foreclosure_fee_pct' | 'cooling_off_days' | 'validity_days';
type FlagKey = 'apr_disclosed' | 'amortization_schedule_present' | 'non_compounding_penal_charges' | 'gro_contact_present' | 'prepayment_clause_disclosed';
type Draft = Record<NumKey, string> & Record<FlagKey, boolean> & { lender_name: string; lender_tier: LenderTier; rate_type: RateType; sanction_date: string };

const EMPTY: Draft = {
  principal: '',
  tenure_months: '',
  emi_amount: '',
  rate_pct: '',
  processing_fee: '',
  foreclosure_fee_pct: '',
  cooling_off_days: '3',
  validity_days: '3',
  apr_disclosed: true,
  amortization_schedule_present: true,
  non_compounding_penal_charges: true,
  gro_contact_present: true,
  prepayment_clause_disclosed: true,
  lender_name: '',
  lender_tier: 'unknown',
  rate_type: 'unknown',
  sanction_date: '',
};

const NUM_LABEL: Record<NumKey, StringKey> = {
  principal: 'k_principal',
  tenure_months: 'k_tenure',
  emi_amount: 'k_emi',
  rate_pct: 'k_rate',
  processing_fee: 'k_fee',
  foreclosure_fee_pct: 'k_foreclosure',
  cooling_off_days: 'k_cooling',
  validity_days: 'k_validity',
};

const API_TO_FIELD: Record<string, NumKey> = {
  principal_or_cash_price: 'principal',
  tenure_months: 'tenure_months',
  emi_amount: 'emi_amount',
  advertised_rate_pct: 'rate_pct',
  processing_fee: 'processing_fee',
  foreclosure_fee_pct: 'foreclosure_fee_pct',
  cooling_off_days: 'cooling_off_days',
  kfs_validity_working_days: 'validity_days',
};

const FLAGS: FlagKey[] = ['apr_disclosed', 'amortization_schedule_present', 'non_compounding_penal_charges', 'gro_contact_present', 'prepayment_clause_disclosed'];
const TIERS: LenderTier[] = ['major_commercial_bank', 'nbfc_ul', 'nbfc_ml', 'sfb', 'coop_bank', 'unknown'];

const s = (n: number | null | undefined) => (n == null ? '' : String(n));

const toFields = (d: Draft): KfsFields => ({
  lender_name: d.lender_name,
  lender_tier: d.lender_tier,
  rate_type: d.rate_type,
  sanction_date: d.sanction_date,
  principal: parseUserNumber(d.principal),
  tenure_months: parseUserNumber(d.tenure_months),
  emi_amount: parseUserNumber(d.emi_amount),
  rate_pct: parseUserNumber(d.rate_pct),
  processing_fee: parseUserNumber(d.processing_fee),
  foreclosure_fee_pct: parseUserNumber(d.foreclosure_fee_pct),
  cooling_off_days: parseUserNumber(d.cooling_off_days),
  validity_days: parseUserNumber(d.validity_days),
  apr_disclosed: d.apr_disclosed,
  amortization_schedule_present: d.amortization_schedule_present,
  non_compounding_penal_charges: d.non_compounding_penal_charges,
  gro_contact_present: d.gro_contact_present,
  prepayment_clause_disclosed: d.prepayment_clause_disclosed,
});

const fromFields = (f: KfsFields): Draft => ({
  ...f,
  principal: s(f.principal),
  tenure_months: s(f.tenure_months),
  emi_amount: s(f.emi_amount),
  rate_pct: s(f.rate_pct),
  processing_fee: s(f.processing_fee),
  foreclosure_fee_pct: s(f.foreclosure_fee_pct),
  cooling_off_days: s(f.cooling_off_days),
  validity_days: s(f.validity_days),
});

type Phase = 'idle' | 'loading' | 'password' | 'done' | 'scanned' | 'error';

export default function Kfs() {
  const { t } = useLang();
  const nav = useNavigate();
  const { setRecord } = useAudit();
  const [draft, setDraft] = useState<Draft>(EMPTY);
  const [phase, setPhase] = useState<Phase>('idle');
  const [progress, setProgress] = useState<{ n: number; total: number } | null>(null);
  const [pw, setPw] = useState('');
  const [pwWrong, setPwWrong] = useState(false);
  const [scrub, setScrub] = useState<ScrubResult | null>(null);
  const [pages, setPages] = useState(0);
  const [found, setFound] = useState<Set<string>>(new Set());
  const [printedApr, setPrintedApr] = useState<number | null>(null);
  const [sample, setSample] = useState(false);
  const [contribute, setContribute] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<HumanError | null>(null);
  const [invalid, setInvalid] = useState<Set<string>>(new Set());
  const bytes = useRef<ArrayBuffer | null>(null);
  const fileRef = useRef<HTMLInputElement>(null);

  const set = <K extends keyof Draft>(k: K) => (v: Draft[K]) => {
    setDraft((d) => ({ ...d, [k]: v }));
    setInvalid((x) => {
      const n = new Set(x);
      n.delete(k);
      return n;
    });
  };

  async function readPdf(password?: string) {
    if (!bytes.current) return;
    setPhase('loading');
    setProgress(null);
    try {
      const { extractPdfText, PdfPasswordError } = await import('../lib/pdfText');
      try {
        const { text, pages: n } = await extractPdfText(bytes.current, password, (p, total) => setProgress({ n: p, total }));
        setPages(n);
        // SAFETY: scrub first, then detect on the scrubbed text only. Raw text is dropped here.
        const scrubbed = scrubText(text);
        setScrub(scrubbed);
        bytes.current = null;
        setPw('');
        if (looksScanned(scrubbed.text)) {
          setPhase('scanned');
          setFound(new Set());
          return;
        }
        const d = detectKfs(scrubbed.text);
        setFound(new Set(d.found));
        setPrintedApr(d.aprPct);
        setDraft((prev) => ({
          ...prev,
          lender_name: d.lenderName ? scrubField(d.lenderName) : prev.lender_name,
          principal: d.principal != null ? String(d.principal) : prev.principal,
          tenure_months: d.tenureMonths != null ? String(d.tenureMonths) : prev.tenure_months,
          emi_amount: d.emi != null ? String(d.emi) : prev.emi_amount,
          rate_pct: d.ratePct != null ? String(d.ratePct) : prev.rate_pct,
          processing_fee: d.processingFee != null ? String(d.processingFee) : prev.processing_fee,
          foreclosure_fee_pct: d.foreclosurePct != null ? String(d.foreclosurePct) : prev.foreclosure_fee_pct,
          cooling_off_days: d.coolingOffDays != null ? String(d.coolingOffDays) : prev.cooling_off_days,
          validity_days: d.validityDays != null ? String(d.validityDays) : prev.validity_days,
          rate_type: d.rateType !== 'unknown' ? d.rateType : prev.rate_type,
          sanction_date: d.sanctionDate ?? prev.sanction_date,
          ...d.flags,
        }));
        setPhase('done');
      } catch (e) {
        if (e instanceof PdfPasswordError) {
          setPwWrong(e.incorrect);
          setPhase('password');
          return;
        }
        throw e;
      }
    } catch {
      bytes.current = null;
      setPhase('error');
    }
  }

  async function onFile(file?: File) {
    if (!file) return;
    setError(null);
    setScrub(null);
    setSample(false);
    setPwWrong(false);
    bytes.current = await file.arrayBuffer();
    if (fileRef.current) fileRef.current.value = '';
    await readPdf();
  }

  async function run(fields: KfsFields, isSample: boolean) {
    const missing = missingKfs(fields);
    if (missing.length) {
      setInvalid(new Set(missing));
      setError({ key: 'err_validation', fields: missing });
      return;
    }
    setBusy(true);
    setError(null);
    try {
      const payload = buildKfsPayload(fields, { sample: isSample, contribute });
      const audit = await api.auditKfs(payload);
      setRecord({
        audit,
        mode: 'kfs_pdf',
        lenderName: payload.lender_name,
        tenureMonths: payload.tenure_months,
        sample: isSample,
        coolingOffDays: payload.kfs_flags?.cooling_off_days,
      });
      nav('/result');
    } catch (e) {
      const h = humanizeError(e);
      setError(h);
      setInvalid(new Set(h.fields.map((f) => API_TO_FIELD[f]).filter(Boolean)));
    } finally {
      setBusy(false);
    }
  }

  const trySample = () => {
    setDraft(fromFields(SAMPLE_KFS));
    setSample(true);
    setContribute(false);
    setPhase('idle');
    setScrub(null);
    setFound(new Set());
    void run(SAMPLE_KFS, true);
  };

  const fieldLabel = (f: string) => {
    const k = API_TO_FIELD[f] ?? (f in NUM_LABEL ? (f as NumKey) : undefined);
    return k ? t(NUM_LABEL[k]) : undefined;
  };

  const num = (k: NumKey, opts: { prefix?: string; suffix?: string; numeric?: boolean } = {}) => (
    <NumberField
      label={t(NUM_LABEL[k])}
      value={draft[k]}
      onChange={set(k)}
      prefix={opts.prefix}
      suffix={opts.suffix}
      invalid={invalid.has(k)}
      inputMode={opts.numeric ? 'numeric' : 'decimal'}
      badge={found.has(FOUND_KEY[k]) ? t('detected') : undefined}
    />
  );

  const piiList = scrub
    ? (Object.entries(scrub.counts) as [PiiKind, number][])
        .filter(([, n]) => n > 0)
        .map(([k, n]) => `${n} × ${t(`pii_${k}` as StringKey)}`)
        .join(', ')
    : '';

  return (
    <Page title={t('kfsTitle')}>
      <p className="mt-2 text-ink-soft">{t('kfsIntro')}</p>

      <div className="mt-5 flex flex-wrap gap-3">
        <label className={`btn-primary flex-1 cursor-pointer ${phase === 'loading' || busy ? 'pointer-events-none opacity-60' : ''}`}>
          <IconDoc className="h-5 w-5" />
          {t('choosePdf')}
          <input ref={fileRef} type="file" accept="application/pdf,.pdf" className="sr-only" onChange={(e) => void onFile(e.target.files?.[0])} />
        </label>
        <button type="button" className="btn-secondary flex-1" onClick={trySample} disabled={busy || phase === 'loading'}>
          {t('trySample')}
        </button>
      </div>

      <div className="min-h-[28px] pt-3" aria-live="polite">
        {phase === 'loading' && <Spinner label={progress ? t('pdfReading', { n: progress.n, total: progress.total }) : t('pdfLoading')} />}
        {phase === 'scanned' && (
          <p className="flex items-start gap-2 font-semibold text-caution">
            <IconAlert className="mt-1 h-5 w-5 shrink-0" />
            {t('pdfScanned')}
          </p>
        )}
        {phase === 'error' && (
          <p className="flex items-start gap-2 font-semibold text-caution">
            <IconAlert className="mt-1 h-5 w-5 shrink-0" />
            {t('pdfError')}
          </p>
        )}
      </div>

      {phase === 'password' && (
        <form
          className="card mt-2 border-accent/40"
          onSubmit={(e) => {
            e.preventDefault();
            void readPdf(pw);
          }}
        >
          <h2 className="flex items-center gap-2 text-[19px] font-bold">
            <IconLock className="h-5 w-5 text-accent" />
            {t('pdfPasswordTitle')}
          </h2>
          <p className="mt-1 text-[15px] text-ink-muted">{t('pdfPasswordHint')}</p>
          <div className="mt-3 flex gap-2">
            <input
              type="password"
              className="input flex-1"
              value={pw}
              onChange={(e) => setPw(e.target.value)}
              autoComplete="off"
              aria-label={t('pdfPasswordTitle')}
              aria-invalid={pwWrong || undefined}
              autoFocus
            />
            <button type="submit" className="btn-primary" disabled={!pw}>
              {t('unlock')}
            </button>
          </div>
          {pwWrong && (
            <p role="alert" className="mt-2 text-[15px] font-semibold text-trap">
              {t('pdfPasswordWrong')}
            </p>
          )}
        </form>
      )}

      {scrub && (
        <div className="mt-2 rounded-2xl border border-accent/25 bg-accent-tint p-4">
          <p className="flex items-center gap-2 font-bold text-accent-dark">
            <IconShield className="h-5 w-5" />
            {t('zeroPiiSent')}
          </p>
          <p className="mt-1 text-[15px] text-ink-soft">{scrub.total > 0 ? t('scrubbedSummary', { list: piiList }) : t('scrubbedNone')}</p>
          <p className="text-[14px] text-ink-muted">{t('pdfPages', { n: pages })}</p>
          {scrub.text.trim() && (
            <details className="mt-2">
              <summary className="min-h-[44px] py-2 text-[15px] font-semibold text-accent underline underline-offset-2">{t('showScrubbed')}</summary>
              <pre className="max-h-64 overflow-auto whitespace-pre-wrap rounded-lg bg-card p-3 text-[13px]">{scrub.text.slice(0, 6000)}</pre>
            </details>
          )}
        </div>
      )}

      <form
        className="card mt-4"
        noValidate
        onSubmit={(e: FormEvent) => {
          e.preventDefault();
          void run(toFields(draft), sample);
        }}
      >
        <h2 className="text-[19px] font-bold">{phase === 'idle' && !sample ? t('manual4') : t('kfsFieldsTitle')}</h2>
        {sample && <p className="mt-2 inline-block rounded-full bg-caution-tint px-3 py-1 text-[14px] font-semibold text-caution">{t('sampleBadge')}</p>}
        {printedApr != null && <p className="mt-2 text-[15px] text-ink-soft">{t('printedApr', { apr: formatPct(printedApr) })}</p>}

        <div className="mt-4 grid gap-4 sm:grid-cols-2">
          {num('principal', { prefix: '₹' })}
          {num('tenure_months', { numeric: true })}
          {num('emi_amount', { prefix: '₹' })}
          {num('rate_pct', { suffix: '%' })}
          {num('processing_fee', { prefix: '₹' })}
          {num('foreclosure_fee_pct', { suffix: '%' })}
          <div>
            <label htmlFor="rate-type" className="mb-1 block text-[15px] font-semibold text-ink-soft">
              {t('k_rate_type')}
            </label>
            <select id="rate-type" className="input" value={draft.rate_type} onChange={(e) => set('rate_type')(e.target.value as RateType)}>
              <option value="floating">{t('rt_floating')}</option>
              <option value="fixed">{t('rt_fixed')}</option>
              <option value="unknown">{t('rt_unknown')}</option>
            </select>
          </div>
          <div>
            <label htmlFor="sanction" className="mb-1 block text-[15px] font-semibold text-ink-soft">
              {t('k_sanction_date')}
            </label>
            <input id="sanction" type="date" className="input" value={draft.sanction_date} onChange={(e) => set('sanction_date')(e.target.value)} />
          </div>
          <TextField label={t('f_lender_name')} value={draft.lender_name} onChange={set('lender_name')} maxLength={80} />
          <div>
            <label htmlFor="tier" className="mb-1 block text-[15px] font-semibold text-ink-soft">
              {t('k_tier')}
            </label>
            <select id="tier" className="input" value={draft.lender_tier} onChange={(e) => set('lender_tier')(e.target.value as LenderTier)}>
              {TIERS.map((x) => (
                <option key={x} value={x}>
                  {t(`tier_${x}` as StringKey)}
                </option>
              ))}
            </select>
          </div>
          {num('cooling_off_days', { numeric: true })}
          {num('validity_days', { numeric: true })}
        </div>

        <fieldset className="mt-5 border-t border-line pt-4">
          <legend className="pt-4 font-bold">{t('flagsTitle')}</legend>
          <div className="mt-2 grid gap-3">
            {FLAGS.map((f) => (
              <Checkbox key={f} label={t(`fl_${f}` as StringKey)} checked={draft[f]} onChange={set(f)} />
            ))}
          </div>
        </fieldset>

        <div className="mt-5 border-t border-line pt-4">
          <Checkbox label={t('contribute')} hint={sample ? t('contributeSampleOff') : t('contributeHint')} checked={contribute && !sample} disabled={sample} onChange={setContribute} />
        </div>

        {error && <ErrorBox error={error} fieldLabel={fieldLabel} />}

        <button type="submit" className="btn-primary mt-5 w-full text-[18px]" disabled={busy || phase === 'loading'}>
          {busy ? <Spinner label={t('checking')} /> : t('check')}
        </button>
      </form>
    </Page>
  );
}

const FOUND_KEY: Record<NumKey, string> = {
  principal: 'principal',
  tenure_months: 'tenure',
  emi_amount: 'emi',
  rate_pct: 'rate',
  processing_fee: 'processingFee',
  foreclosure_fee_pct: 'foreclosure',
  cooling_off_days: 'coolingOff',
  validity_days: 'validity',
};
