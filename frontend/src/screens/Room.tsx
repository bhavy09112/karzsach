import { useState, type FormEvent } from 'react';
import { useParams } from 'react-router-dom';
import { api } from '../api/client';
import { humanizeError, type HumanError } from '../api/errors';
import type { Decision, VerdictLevel } from '../api/types';
import { DECISION_STYLE } from '../components/AskSomeone';
import { RateCompare } from '../components/RateCompare';
import { ErrorBox, IconCheck, Page, Spinner, TextField, VerdictBadge } from '../components/ui';
import { useLang } from '../i18n/lang';
import type { StringKey } from '../i18n/strings';
import { formatDateTime, formatINR, normaliseRoomCode } from '../lib/format';
import { scrubField } from '../lib/scrub';
import { useRoomLive } from '../lib/useRoomLive';

const DECISIONS: Decision[] = ['PAUSE_WAIT', 'PROCEED_CAREFUL', 'REJECT_TRAP'];
const VERDICTS: VerdictLevel[] = ['HIGH_TRAP', 'CAUTION', 'FAIR_DISCLOSED'];

export default function Room() {
  const { t, lang } = useLang();
  const { id = '' } = useParams();
  const roomId = normaliseRoomCode(id);
  const { room, error, mode, setRoom } = useRoomLive(roomId);
  const [decision, setDecision] = useState<Decision | null>(null);
  const [note, setNote] = useState('');
  const [who, setWho] = useState('');
  const [busy, setBusy] = useState(false);
  const [sendErr, setSendErr] = useState<HumanError | null>(null);
  const [sent, setSent] = useState(false);

  const submit = async (e: FormEvent) => {
    e.preventDefault();
    if (!decision) return;
    setBusy(true);
    setSendErr(null);
    try {
      const updated = await api.respondRoom(roomId, {
        decision,
        note: scrubField(note).slice(0, 400),
        responder_label: scrubField(who).slice(0, 40) || (lang === 'hi' ? 'परिवार' : 'Family'),
      });
      setRoom(updated);
      setSent(true);
    } catch (err) {
      setSendErr(humanizeError(err, 'room'));
    } finally {
      setBusy(false);
    }
  };

  if (!room) {
    const h = error ? humanizeError(error, 'room') : null;
    return (
      <Page title={t('roomTitle')}>
        {h ? (
          <ErrorBox error={h} onRetry={h.key !== 'roomNotFound' ? () => window.location.reload() : undefined} />
        ) : (
          <div className="mt-6" role="status" aria-live="polite">
            <div className="ks-skeleton h-6 w-3/4" />
            <div className="ks-skeleton mt-4 h-48 w-full" />
            <span className="sr-only">{t('roomLoading')}</span>
          </div>
        )}
      </Page>
    );
  }

  const s = room.summary;
  const level: VerdictLevel = VERDICTS.includes(s.verdict_level as VerdictLevel) ? (s.verdict_level as VerdictLevel) : 'CAUTION';
  const headline = lang === 'hi' ? s.headline_hi || s.headline_en : s.headline_en;
  const hasRates = typeof s.advertised_rate_pct === 'number' && typeof s.true_effective_apr_pct === 'number';

  return (
    <Page title={t('roomTitle')}>
      <p className="mt-2 text-ink-soft">{t('roomFrom', { name: room.sender_label })}</p>

      <section className="card ks-rise mt-4" aria-label={headline || t('resultTitle')}>
        <div className="flex flex-wrap items-center gap-2">
          <VerdictBadge level={level} large />
          {s.demo && <span className="rounded-full bg-caution-tint px-3 py-1 text-[13px] font-semibold text-caution">{t('demoCard')}</span>}
        </div>
        {s.lender_name && <p className="mt-3 text-[15px] text-ink-muted">{s.lender_name}</p>}
        {headline && <p className="mt-1 text-[19px] font-bold leading-snug">{headline}</p>}
        {hasRates && (
          <div className="mt-4">
            <RateCompare advertised={s.advertised_rate_pct!} trueApr={s.true_effective_apr_pct!} hidden={s.hidden_rupee_cost} level={level} compact loan={!!s.audit_mode && s.audit_mode !== 'no_cost_emi'} />
          </div>
        )}
        {typeof s.total_paid_with_gst === 'number' && (
          <p className="mt-3 text-[15px] text-ink-soft">
            {t('totalPaid')}: <span className="num font-semibold text-ink">{formatINR(s.total_paid_with_gst)}</span>
          </p>
        )}
      </section>

      {sent ? (
        <p role="status" className="ks-rise mt-4 flex items-start gap-2 rounded-xl border border-fair-line bg-fair-tint p-4 font-semibold text-fair">
          <IconCheck className="mt-1 h-5 w-5 shrink-0" />
          {t('sent')}
        </p>
      ) : (
        <form onSubmit={submit} className="card mt-4">
          <fieldset>
            <legend className="text-[19px] font-bold">{t('decide')}</legend>
            <div className="mt-3 grid gap-2">
              {DECISIONS.map((d) => (
                <label
                  key={d}
                  className={`flex min-h-[56px] cursor-pointer items-center gap-3 rounded-xl border-2 px-4 text-[18px] font-bold transition-colors ${
                    decision === d ? DECISION_STYLE[d] : 'border-line bg-card text-ink hover:border-ink/40'
                  }`}
                >
                  <input type="radio" name="decision" value={d} checked={decision === d} onChange={() => setDecision(d)} className="h-5 w-5 accent-accent" />
                  {t(`dec_${d}` as StringKey)}
                </label>
              ))}
            </div>
          </fieldset>
          <div className="mt-4 grid gap-4">
            <div>
              <label htmlFor="note" className="mb-1 block text-[15px] font-semibold text-ink-soft">
                {t('note')}
              </label>
              <textarea id="note" className="input min-h-[88px] py-2" maxLength={400} placeholder={t('notePh')} value={note} onChange={(e) => setNote(e.target.value)} />
            </div>
            <TextField label={t('responderLabel')} placeholder={t('responderPh')} value={who} onChange={setWho} maxLength={40} />
          </div>
          {sendErr && <ErrorBox error={sendErr} />}
          <button type="submit" className="btn-primary mt-5 w-full text-[18px]" disabled={!decision || busy}>
            {busy ? <Spinner label={t('sending')} /> : t('send')}
          </button>
        </form>
      )}

      {room.responses.length > 0 && (
        <section className="card mt-4" aria-live="polite">
          <h2 className="eyebrow">{t('previousReplies')}</h2>
          <ul className="mt-2 grid gap-2">
            {room.responses.map((r, i) => (
              <li key={`${r.responded_at}-${i}`} className={`rounded-xl border p-3 ${DECISION_STYLE[r.decision]}`}>
                <p className="font-bold">
                  {r.responder_label}: {t(`dec_${r.decision}` as StringKey)}
                </p>
                {r.note && <p className="text-ink">“{r.note}”</p>}
                <p className="text-[13px] text-ink-muted">{formatDateTime(r.responded_at, lang)}</p>
              </li>
            ))}
          </ul>
        </section>
      )}

      <p className="mt-4 text-[13px] text-ink-muted">
        {t('roomCode')} <span className="num font-semibold">{room.room_id}</span> · {mode === 'poll' ? t('livePolling') : t('liveOn')} ·{' '}
        {t('roomExpires', { time: formatDateTime(room.expires_at, lang) })}
      </p>
    </Page>
  );
}
