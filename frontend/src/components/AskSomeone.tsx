import { useState } from 'react';
import { api } from '../api/client';
import { humanizeError, type HumanError } from '../api/errors';
import type { CoBuyerRoom, Decision } from '../api/types';
import { useLang } from '../i18n/lang';
import type { StringKey } from '../i18n/strings';
import { formatDateTime } from '../lib/format';
import { buildRoomSummary } from '../lib/payloads';
import { scrubField } from '../lib/scrub';
import { useRoomLive } from '../lib/useRoomLive';
import type { AuditRecord } from '../state/audit';
import { CopyButton, ErrorBox, IconShare, IconUsers, Spinner, TextField } from './ui';

export function roomLink(id: string): string {
  return `${window.location.origin}${window.location.pathname}#/room/${id}`;
}

export const DECISION_STYLE: Record<Decision, string> = {
  PAUSE_WAIT: 'border-caution-line bg-caution-tint text-caution',
  PROCEED_CAREFUL: 'border-fair-line bg-fair-tint text-fair',
  REJECT_TRAP: 'border-trap-line bg-trap-tint text-trap',
};

const ROOM_KEY = 'ks.room';

export function AskSomeone({ record }: { record: AuditRecord }) {
  const { t, lang } = useLang();
  const [label, setLabel] = useState('');
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<HumanError | null>(null);
  const [created, setCreated] = useState<CoBuyerRoom | null>(() => {
    try {
      const saved = JSON.parse(sessionStorage.getItem(ROOM_KEY) || 'null') as CoBuyerRoom | null;
      return saved && saved.audit_id === record.audit.audit_id ? saved : null;
    } catch {
      return null;
    }
  });
  const { room, mode } = useRoomLive(created?.room_id ?? null, created);

  const create = async () => {
    setBusy(true);
    setError(null);
    try {
      const r = await api.createRoom({
        audit_id: record.audit.audit_id,
        sender_label: scrubField(label).slice(0, 40) || (lang === 'hi' ? 'आपके परिजन' : 'Your family member'),
        summary: buildRoomSummary(record.audit, record.lenderName, record.tenureMonths, record.sample, record.mode),
      });
      setCreated(r);
      try {
        sessionStorage.setItem(ROOM_KEY, JSON.stringify(r));
      } catch {
        /* ignore */
      }
    } catch (e) {
      setError(humanizeError(e));
    } finally {
      setBusy(false);
    }
  };

  const current = room ?? created;
  const link = current ? roomLink(current.room_id) : '';
  const shareText = current ? `${lang === 'hi' ? record.audit.headline_hi : record.audit.headline_en}\n${link}` : '';
  const latest = current?.responses[current.responses.length - 1];

  return (
    <section className="card mt-4 border-accent/40" aria-labelledby="ask-h">
      <h2 id="ask-h" className="flex items-center gap-2 text-[19px] font-bold">
        <IconUsers className="h-5 w-5 text-accent" />
        {t('askTitle')}
      </h2>
      {!current ? (
        <>
          <p className="mt-1 text-[15px] text-ink-soft">{t('askIntro')}</p>
          <div className="mt-3">
            <TextField label={t('yourLabel')} placeholder={t('yourLabelPh')} value={label} onChange={setLabel} maxLength={40} />
          </div>
          {error && <ErrorBox error={error} onRetry={create} />}
          <button type="button" className="btn-primary mt-4 w-full" onClick={() => void create()} disabled={busy}>
            {busy ? <Spinner label={t('creatingRoom')} /> : t('askCta')}
          </button>
        </>
      ) : (
        <div className="mt-3">
          <div className="flex items-center justify-between gap-3 rounded-xl bg-paper p-4">
            <div>
              <p className="eyebrow">{t('roomCode')}</p>
              <p className="num font-display text-[40px] leading-none tracking-[0.18em]">{current.room_id}</p>
            </div>
            <span className="inline-flex items-center gap-2 text-[14px] font-semibold text-accent" role="status">
              <span className={`h-2.5 w-2.5 rounded-full bg-accent ${mode === 'sse' ? 'ks-pulse' : ''}`} aria-hidden="true" />
              {mode === 'poll' ? t('livePolling') : t('liveOn')}
            </span>
          </div>
          <p className="mt-3 break-all text-[15px] text-ink-soft">
            <span className="font-semibold">{t('shareLink')}: </span>
            {link}
          </p>
          <div className="mt-3 flex flex-wrap gap-2">
            <CopyButton text={link} label={t('copyLink')} />
            <a className="btn-secondary min-h-[44px] text-[15px]" href={`https://wa.me/?text=${encodeURIComponent(shareText)}`} target="_blank" rel="noopener noreferrer">
              {t('shareWhatsApp')}
            </a>
            {typeof navigator !== 'undefined' && 'share' in navigator && (
              <button type="button" className="btn-secondary min-h-[44px] text-[15px]" onClick={() => void navigator.share({ title: 'KarzSach', text: shareText }).catch(() => undefined)}>
                <IconShare className="h-4 w-4" />
                {t('shareNative')}
              </button>
            )}
          </div>
          <p className="mt-2 text-[13px] text-ink-muted">{t('roomExpires', { time: formatDateTime(current.expires_at, lang) })}</p>

          <div className="mt-4" aria-live="assertive">
            {latest ? (
              <div className={`ks-rise rounded-xl border-2 p-4 ${DECISION_STYLE[latest.decision]}`}>
                <p className="text-[14px] font-semibold">{t('theyReplied', { name: latest.responder_label })}</p>
                <p className="text-[24px] font-bold leading-tight">{t(`dec_${latest.decision}` as StringKey)}</p>
                {latest.note && <p className="mt-1 text-ink">“{latest.note}”</p>}
              </div>
            ) : (
              <p className="flex items-center gap-2 text-ink-muted">
                <span className="ks-pulse h-2 w-2 rounded-full bg-ink-muted" aria-hidden="true" />
                {t('waitingReply')}
              </p>
            )}
          </div>
        </div>
      )}
    </section>
  );
}
