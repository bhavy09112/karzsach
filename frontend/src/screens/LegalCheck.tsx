import { useState, type FormEvent } from 'react';
import { useNavigate } from 'react-router-dom';
import { api } from '../api/client';
import { humanizeError, type HumanError } from '../api/errors';
import type { DlaSearchResponse, FullAuditResponse } from '../api/types';
import { RateCompare } from '../components/RateCompare';
import { ErrorBox, ExternalLink, IconAlert, IconCheck, IconSearch, NumberField, Page, Section, Spinner, VerdictBadge } from '../components/ui';
import { useLang } from '../i18n/lang';
import { formatPct, parseUserNumber } from '../lib/format';
import { buildFlatPayload, SAMPLE_FLAT, type FlatFields } from '../lib/payloads';
import { scrubField } from '../lib/scrub';
import { useAudit } from '../state/audit';

const RBI_DLA_URL = 'https://www.rbi.org.in/commonman/English/Scripts/DigitalLendingApps.aspx';

function DlaSearch() {
  const { t } = useLang();
  const [q, setQ] = useState('');
  const [busy, setBusy] = useState(false);
  const [res, setRes] = useState<DlaSearchResponse | null>(null);
  const [error, setError] = useState<HumanError | null>(null);

  const search = async (e?: FormEvent) => {
    e?.preventDefault();
    const query = scrubField(q).slice(0, 100);
    if (!query) return;
    setBusy(true);
    setError(null);
    try {
      setRes(await api.dlaSearch(query));
    } catch (err) {
      setError(humanizeError(err));
    } finally {
      setBusy(false);
    }
  };

  return (
    <Section title={t('legalTitle')} icon={<IconSearch className="h-5 w-5 text-accent" />}>
      <p className="text-[15px] text-ink-soft">{t('legalIntro')}</p>
      <form onSubmit={search} className="mt-3 flex gap-2" role="search">
        <label htmlFor="dla-q" className="sr-only">
          {t('searchPh')}
        </label>
        <input id="dla-q" className="input flex-1" placeholder={t('searchPh')} value={q} onChange={(e) => setQ(e.target.value)} maxLength={100} autoComplete="off" />
        <button type="submit" className="btn-primary" disabled={busy || !q.trim()}>
          {busy ? <Spinner label={t('searching')} /> : t('search')}
        </button>
      </form>
      {error && <ErrorBox error={error} onRetry={() => void search()} />}

      <div aria-live="polite">
        {res && (
          <div className="mt-4">
            {res.matches.length === 0 ? (
              <p className="flex items-start gap-2 rounded-xl border border-caution-line bg-caution-tint p-3 font-semibold text-caution">
                <IconAlert className="mt-1 h-5 w-5 shrink-0" />
                {t('noMatches', { q: res.query, n: res.curated_registry_size ?? '' })}
              </p>
            ) : (
              <>
                <p className="eyebrow">{t('matchesFound', { n: res.total_matches })}</p>
                <ul className="mt-2 grid gap-3">
                  {res.matches.map((m) => (
                    <li key={m.app_id} className="rounded-xl border border-fair-line bg-fair-tint/60 p-3">
                      <p className="flex items-center gap-2 font-bold text-fair">
                        <IconCheck className="h-5 w-5" />
                        {m.app_name}
                      </p>
                      <dl className="mt-1 grid gap-0.5 text-[15px] text-ink">
                        <div>
                          <dt className="inline text-ink-muted">{t('regulatedEntity')}: </dt>
                          <dd className="inline font-semibold">{m.regulated_entity}</dd>
                        </div>
                        <div>
                          <dt className="inline text-ink-muted">{t('lsp')}: </dt>
                          <dd className="inline">{m.lsp_name}</dd>
                        </div>
                        {m.gro_email && (
                          <div>
                            <dt className="inline text-ink-muted">{t('gro')}: </dt>
                            <dd className="inline break-all">{m.gro_email}</dd>
                          </div>
                        )}
                        <div>
                          <dt className="inline text-ink-muted">{t('verifiedOn')}: </dt>
                          <dd className="inline">{m.verified_on}</dd>
                        </div>
                      </dl>
                      <p className="mt-1 text-[14px]">
                        <ExternalLink href={m.official_url}>{t('officialSite')}</ExternalLink>
                      </p>
                    </li>
                  ))}
                </ul>
              </>
            )}
          </div>
        )}
      </div>

      <p className="mt-4 border-l-2 border-caution-line pl-3 text-[15px] text-ink-soft">{t('dlaAbsenceNote')}</p>
      <p className="mt-2">
        <ExternalLink href={res?.rbi_direct_check_url || RBI_DLA_URL}>{t('rbiDirect')}</ExternalLink>
      </p>
    </Section>
  );
}

type FlatDraft = { principal: string; rate_pct: string; tenure_months: string; processing_fee: string; basis: FlatFields['basis'] };

function FlatConverter() {
  const { t } = useLang();
  const nav = useNavigate();
  const { setRecord } = useAudit();
  const [d, setD] = useState<FlatDraft>({ principal: '', rate_pct: '', tenure_months: '', processing_fee: '', basis: 'flat_monthly' });
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<HumanError | null>(null);
  const [result, setResult] = useState<{ audit: FullAuditResponse; fields: FlatFields; sample: boolean } | null>(null);

  const toFields = (x: FlatDraft): FlatFields => ({
    principal: parseUserNumber(x.principal),
    rate_pct: parseUserNumber(x.rate_pct),
    tenure_months: parseUserNumber(x.tenure_months),
    processing_fee: parseUserNumber(x.processing_fee),
    basis: x.basis,
    lender_name: '',
  });

  const run = async (fields: FlatFields, sample: boolean) => {
    const missing = (['principal', 'rate_pct', 'tenure_months'] as const).filter((k) => !(Number(fields[k]) > 0));
    if (missing.length) {
      setError({ key: 'err_validation', fields: missing.map(String) });
      return;
    }
    setBusy(true);
    setError(null);
    try {
      const audit = await api.auditKfs(buildFlatPayload(fields, { sample, contribute: false }));
      setResult({ audit, fields, sample });
    } catch (e) {
      setError(humanizeError(e));
    } finally {
      setBusy(false);
    }
  };

  const labels: Record<string, string> = {
    principal: t('flat_principal'),
    principal_or_cash_price: t('flat_principal'),
    rate_pct: t('flat_rate'),
    advertised_rate_pct: t('flat_rate'),
    tenure_months: t('flat_tenure'),
    processing_fee: t('flat_fee'),
  };

  return (
    <Section title={t('flatTitle')}>
      <p className="text-[15px] text-ink-soft">{t('flatIntro')}</p>
      <form
        className="mt-3 grid gap-4"
        noValidate
        onSubmit={(e) => {
          e.preventDefault();
          void run(toFields(d), false);
        }}
      >
        <NumberField label={t('flat_principal')} prefix="₹" value={d.principal} onChange={(v) => setD({ ...d, principal: v })} />
        <div>
          <NumberField label={t('flat_rate')} suffix="%" value={d.rate_pct} onChange={(v) => setD({ ...d, rate_pct: v })} />
          <div className="mt-2 grid grid-cols-2 gap-2" role="radiogroup" aria-label={t('flat_rate')}>
            {(['flat_monthly', 'flat_annual'] as const).map((b) => (
              <label key={b} className={`flex min-h-[44px] cursor-pointer items-center justify-center gap-2 rounded-xl border text-[15px] font-semibold ${d.basis === b ? 'border-accent bg-accent-tint text-accent-dark' : 'border-line bg-card'}`}>
                <input type="radio" name="basis" className="sr-only" checked={d.basis === b} onChange={() => setD({ ...d, basis: b })} />
                {b === 'flat_monthly' ? t('flat_basis_monthly') : t('flat_basis_annual')}
              </label>
            ))}
          </div>
        </div>
        <NumberField label={t('flat_tenure')} inputMode="numeric" value={d.tenure_months} onChange={(v) => setD({ ...d, tenure_months: v })} />
        <NumberField label={t('flat_fee')} prefix="₹" value={d.processing_fee} onChange={(v) => setD({ ...d, processing_fee: v })} />
        {error && <ErrorBox error={error} fieldLabel={(f) => labels[f]} />}
        <div className="flex flex-wrap gap-3">
          <button type="submit" className="btn-primary flex-1" disabled={busy}>
            {busy ? <Spinner label={t('checking')} /> : t('convert')}
          </button>
          <button
            type="button"
            className="btn-secondary flex-1"
            disabled={busy}
            onClick={() => {
              setD({ principal: String(SAMPLE_FLAT.principal), rate_pct: String(SAMPLE_FLAT.rate_pct), tenure_months: String(SAMPLE_FLAT.tenure_months), processing_fee: '', basis: SAMPLE_FLAT.basis });
              void run(SAMPLE_FLAT, true);
            }}
          >
            {t('trySample')}
          </button>
        </div>
      </form>

      <div aria-live="polite">
        {result && (
          <div className="ks-rise mt-5 rounded-xl border border-line bg-paper p-4">
            <div className="flex flex-wrap items-center gap-2">
              <VerdictBadge level={result.audit.verdict_level} />
              {result.sample && <span className="rounded-full bg-caution-tint px-3 py-1 text-[13px] font-semibold text-caution">{t('sampleBadge')}</span>}
            </div>
            <p className="mt-2 text-[17px] font-bold">
              {t('flatResult', {
                flat: `${formatPct(result.fields.rate_pct)} ${result.fields.basis === 'flat_monthly' ? t('flat_basis_monthly') : t('flat_basis_annual')}`,
                apr: formatPct(result.audit.math.true_effective_apr_pct),
              })}
            </p>
            <div className="mt-3">
              <RateCompare advertised={result.audit.math.advertised_annual_rate_pct} trueApr={result.audit.math.true_effective_apr_pct} hidden={result.audit.math.hidden_rupee_cost} level={result.audit.verdict_level} compact loan />
            </div>
            <button
              type="button"
              className="btn-secondary mt-4 w-full"
              onClick={() => {
                setRecord({ audit: result.audit, mode: 'flat_rate_check', lenderName: 'Not specified', tenureMonths: result.fields.tenure_months ?? undefined, sample: result.sample });
                nav('/result');
              }}
            >
              {t('seeFull')}
            </button>
          </div>
        )}
      </div>
    </Section>
  );
}

export default function LegalCheck() {
  const { t } = useLang();
  return (
    <Page title={t('modeC')}>
      <DlaSearch />
      <FlatConverter />
    </Page>
  );
}
