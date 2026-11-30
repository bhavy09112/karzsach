import { useState, type FormEvent, type ReactNode } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useLang } from '../i18n/lang';
import { IconArrow, IconChart, IconChevron, IconClock, IconDoc, IconReceipt, IconSearch, IconShield } from '../components/ui';
import { normaliseRoomCode } from '../lib/format';

function ModeCard({ to, letter, title, desc, icon }: { to: string; letter: string; title: string; desc: string; icon: ReactNode }) {
  return (
    <li>
      <Link
        to={to}
        className="group flex min-h-[88px] items-center gap-4 rounded-2xl border border-line bg-card p-4 transition-colors hover:border-accent/60 hover:bg-white"
      >
        <span className="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl bg-accent-tint text-accent">{icon}</span>
        <span className="min-w-0 flex-1">
          <span className="block text-[13px] font-semibold text-ink-muted">{letter}</span>
          <span className="block text-[19px] font-bold leading-snug text-ink">{title}</span>
          <span className="block text-[15px] text-ink-muted">{desc}</span>
        </span>
        <IconArrow className="h-5 w-5 shrink-0 text-accent transition-transform motion-safe:group-hover:translate-x-0.5" />
      </Link>
    </li>
  );
}

export default function Home() {
  const { t } = useLang();
  const nav = useNavigate();
  const [code, setCode] = useState('');
  const clean = normaliseRoomCode(code);

  const openRoom = (e: FormEvent) => {
    e.preventDefault();
    if (clean.length >= 6) nav(`/room/${clean}`);
  };

  return (
    <div className="mx-auto w-full max-w-app px-4 pb-6 pt-6 sm:px-6">
      <h1 className="font-display text-[38px] leading-[1.1] sm:text-[48px]">{t('tagline')}</h1>

      <div className="mt-5 flex items-start gap-3 rounded-2xl border border-accent/25 bg-accent-tint p-4">
        <IconShield className="mt-0.5 h-6 w-6 shrink-0 text-accent" />
        <div>
          <p className="font-bold text-accent-dark">{t('zeroPiiTitle')}</p>
          <p className="text-[15px] text-ink-soft">{t('zeroPiiBody')}</p>
        </div>
      </div>

      <h2 className="eyebrow mt-8">{t('chooseTitle')}</h2>
      <ul className="mt-3 grid gap-3">
        <ModeCard to="/checkout" letter="A" title={t('modeA')} desc={t('modeADesc')} icon={<IconReceipt className="h-6 w-6" />} />
        <ModeCard to="/kfs" letter="B" title={t('modeB')} desc={t('modeBDesc')} icon={<IconDoc className="h-6 w-6" />} />
        <ModeCard to="/check" letter="C" title={t('modeC')} desc={t('modeCDesc')} icon={<IconSearch className="h-6 w-6" />} />
      </ul>

      <form onSubmit={openRoom} className="mt-8 rounded-2xl border border-dashed border-ink/25 p-4">
        <label htmlFor="room-code" className="block font-bold">
          {t('haveCode')}
        </label>
        <div className="mt-2 flex gap-2">
          <input
            id="room-code"
            className="input num flex-1 uppercase tracking-[0.25em]"
            placeholder={t('haveCodeHint')}
            value={code}
            onChange={(e) => setCode(e.target.value)}
            autoCapitalize="characters"
            autoComplete="off"
            maxLength={14}
          />
          <button type="submit" className="btn-primary" disabled={clean.length < 6}>
            {t('open')}
          </button>
        </div>
      </form>

      <h2 className="eyebrow mt-8">{t('moreTools')}</h2>
      <ul className="mt-2 divide-y divide-line rounded-2xl border border-line bg-card">
        <li>
          <Link to="/cooling-off" className="flex min-h-[56px] items-center gap-3 px-4 hover:bg-white">
            <IconClock className="h-5 w-5 text-accent" />
            <span className="flex-1 font-semibold">{t('coolingOffLink')}</span>
            <IconChevron className="h-4 w-4 text-ink-muted" />
          </Link>
        </li>
        <li>
          <Link to="/index" className="flex min-h-[56px] items-center gap-3 px-4 hover:bg-white">
            <IconChart className="h-5 w-5 text-accent" />
            <span className="flex-1 font-semibold">{t('indexLink')}</span>
            <IconChevron className="h-4 w-4 text-ink-muted" />
          </Link>
        </li>
      </ul>
    </div>
  );
}
