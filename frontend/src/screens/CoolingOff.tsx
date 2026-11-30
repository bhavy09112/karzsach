import { useEffect, useState, type FormEvent } from 'react';
import { api } from '../api/client';
import { humanizeError, type HumanError } from '../api/errors';
import type { CoolingOffResponse } from '../api/types';
import { ErrorBox, IconCheck, IconClock, NumberField, Page, Spinner, TextField } from '../components/ui';
import { useLang } from '../i18n/lang';
import { formatDateTime, parseUserNumber, splitDuration } from '../lib/format';
import { scrubField } from '../lib/scrub';
import { useAudit } from '../state/audit';

function todayIst(): string {
  return new Date(Date.now() + 5.5 * 3600 * 1000).toISOString().slice(0, 10);
}

function Countdown({ deadline }: { deadline: string }) {
  const { t } = useLang();
  const [now, setNow] = useState(() => Date.now());
  useEffect(() => {
    const id = setInterval(() => setNow(Date.now()), 1000);
    return () => clearInterval(id);
  }, []);
  const left = new Date(deadline).getTime() - now;
  if (left <= 0) return <p className="font-bold text-trap">{t('expired')}</p>;
  const { d, h, m, s } = splitDuration(left);
  const cell = (v: number, u: string) => (
    <div className="rounded-xl bg-paper px-2 py-3 text-center">
      <span className="num block font-display text-[34px] leading-none">{String(v).padStart(2, '0')}</span>
      <span className="text-[13px] text-ink-muted">{u}</span>
    </div>
  );
  return (
    <div className="grid grid-cols-4 gap-2" role="timer" aria-label={`${d} ${t('d')} ${h} ${t('h')} ${m} ${t('m')}`}>
      {cell(d, t('d'))}
      {cell(h, t('h'))}
      {cell(m, t('m'))}
      {cell(s, t('s'))}
    </div>
  );
}

export default function CoolingOff() {
  const { t, lang } = useLang();
  const { record } = useAudit();
  const [lender, setLender] = useState(record?.lenderName && record.lenderName !== 'Not specified' ? record.lenderName : '');
  const [date, setDate] = useState(todayIst());
  const [days, setDays] = useState(String(record?.coolingOffDays && record.coolingOffDays >= 1 ? record.coolingOffDays : 3));
  const [email, setEmail] = useState('');
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<HumanError | null>(null);
  const [res, setRes] = useState<CoolingOffResponse | null>(null);

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    const nDays = parseUserNumber(days);
    const lenderClean = scrubField(lender).slice(0, 120);
    const missing = [!lenderClean && 'lender_name', !(nDays && nDays >= 1 && nDays <= 60) && 'cooling_off_days', !date && 'disbursed_at'].filter(Boolean) as string[];
    if (missing.length) {
      setError({ key: 'err_validation', fields: missing });
      return;
    }
    setBusy(true);
    setError(null);
    try {
      const auditId = record?.audit.audit_id ?? `ks-manual-${Math.random().toString(36).slice(2, 10)}`;
      setRes(
        await api.coolingOff({
          audit_id: auditId,
          lender_name: lenderClean,
          disbursed_at: date,
          cooling_off_days: Math.round(nDays!),
          email: email.trim() || null,
        }),
      );
    } catch (err) {
      setError(humanizeError(err));
    } finally {
      setBusy(false);
    }
  };

  const downloadIcs = () => {
    if (!res) return;
    const url = URL.createObjectURL(new Blob([res.ics_content], { type: 'text/calendar;charset=utf-8' }));
    const a = document.createElement('a');
    a.href = url;
    a.download = res.ics_filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  };

  const labels: Record<string, string> = {
    lender_name: t('c_lender'),
    disbursed_at: t('c_disbursed'),
    cooling_off_days: t('c_days'),
    email: t('c_email'),
  };

  return (
    <Page title={t('coolTitle')}>
      <p className="mt-2 text-ink-soft">{t('coolIntro')}</p>
      <form className="card mt-4 grid gap-4" onSubmit={submit} noValidate>
        <TextField label={t('c_lender')} value={lender} onChange={setLender} maxLength={120} invalid={error?.fields.includes('lender_name')} />
        <div>
          <label htmlFor="disb" className="mb-1 block text-[15px] font-semibold text-ink-soft">
            {t('c_disbursed')}
          </label>
          <input id="disb" type="date" className="input" value={date} onChange={(e) => setDate(e.target.value)} />
        </div>
        <NumberField label={t('c_days')} inputMode="numeric" value={days} onChange={setDays} invalid={error?.fields.includes('cooling_off_days')} />
        <TextField label={t('c_email')} hint={t('c_email_note')} type="email" inputMode="email" autoComplete="email" value={email} onChange={setEmail} maxLength={120} />
        {error && <ErrorBox error={error} fieldLabel={(f) => labels[f]} />}
        <button type="submit" className="btn-primary w-full" disabled={busy}>
          {busy ? <Spinner label={t('loading')} /> : t('setReminder')}
        </button>
      </form>

      <div aria-live="polite">
        {res && (
          <section className="card ks-rise mt-4">
            <h2 className="flex items-center gap-2 text-[19px] font-bold">
              <IconClock className="h-5 w-5 text-accent" />
              {t('timeLeft')}
            </h2>
            <div className="mt-3">
              <Countdown deadline={res.deadline_iso} />
            </div>
            <dl className="mt-4 grid gap-2 text-[15px]">
              <div>
                <dt className="inline text-ink-muted">{t('deadline')}: </dt>
                <dd className="inline font-semibold">{formatDateTime(res.deadline_iso, lang)}</dd>
              </div>
              <div>
                <dt className="inline text-ink-muted">{t('remindAt')}: </dt>
                <dd className="inline">{formatDateTime(res.reminder_iso, lang)}</dd>
              </div>
              <div className="text-[13px] text-ink-muted">{res.rule_cite}</div>
            </dl>
            <button type="button" className="btn-primary mt-4 w-full" onClick={downloadIcs}>
              {t('downloadIcs')}
            </button>
            {email.trim() && (
              <p className={`mt-3 flex items-start gap-2 text-[15px] ${res.ses_scheduled ? 'text-fair' : 'text-ink-muted'}`}>
                {res.ses_scheduled && <IconCheck className="mt-0.5 h-5 w-5 shrink-0" />}
                {res.ses_scheduled ? t('emailScheduled') : t('emailNotScheduled')}
              </p>
            )}
          </section>
        )}
      </div>
    </Page>
  );
}
