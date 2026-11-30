import { useId, useState, type ReactNode, type InputHTMLAttributes } from 'react';
import { Link } from 'react-router-dom';
import { useLang } from '../i18n/lang';
import type { HumanError } from '../api/errors';
import type { StringKey } from '../i18n/strings';
import type { VerdictLevel } from '../api/types';

// ---------- Icons (inline, aria-hidden) ----------
type IconProps = { className?: string };
const svg = (path: ReactNode) =>
  function Icon({ className = 'h-5 w-5' }: IconProps) {
    return (
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2} strokeLinecap="round" strokeLinejoin="round" className={className} aria-hidden="true" focusable="false">
        {path}
      </svg>
    );
  };
export const IconAlert = svg(<><path d="M12 3 2 20h20L12 3Z" /><path d="M12 10v4M12 17.5v.01" /></>);
export const IconStop = svg(<><circle cx="12" cy="12" r="9" /><path d="M8.5 8.5l7 7M15.5 8.5l-7 7" /></>);
export const IconCheck = svg(<><circle cx="12" cy="12" r="9" /><path d="m8 12.5 2.8 2.8L16.5 9.5" /></>);
export const IconShield = svg(<><path d="M12 3 4.5 6v5.5c0 4.6 3.2 8.4 7.5 9.5 4.3-1.1 7.5-4.9 7.5-9.5V6L12 3Z" /><path d="m9 12 2 2 4-4" /></>);
export const IconArrow = svg(<path d="M5 12h14M13 6l6 6-6 6" />);
export const IconBack = svg(<path d="M19 12H5M11 6l-6 6 6 6" />);
export const IconUpload = svg(<><path d="M12 16V4M7 9l5-5 5 5" /><path d="M4 16v3a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-3" /></>);
export const IconDoc = svg(<><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8l-5-5Z" /><path d="M14 3v5h5M9 13h6M9 17h4" /></>);
export const IconReceipt = svg(<><path d="M6 3h12v18l-3-2-3 2-3-2-3 2V3Z" /><path d="M9 8h6M9 12h6" /></>);
export const IconSearch = svg(<><circle cx="11" cy="11" r="6.5" /><path d="m20 20-4.2-4.2" /></>);
export const IconSpeaker = svg(<><path d="M4 9v6h4l5 4V5L8 9H4Z" /><path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12" /></>);
export const IconCopy = svg(<><rect x="8" y="8" width="12" height="12" rx="2" /><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2" /></>);
export const IconUsers = svg(<><circle cx="9" cy="8" r="3.5" /><path d="M2.5 20a6.5 6.5 0 0 1 13 0" /><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8M18.5 20a6.5 6.5 0 0 0-3-5.5" /></>);
export const IconClock = svg(<><circle cx="12" cy="12" r="9" /><path d="M12 7v5l3 2" /></>);
export const IconChart = svg(<><path d="M4 20V4M4 20h16" /><path d="M8 16v-4M12 16V8M16 16v-6" /></>);
export const IconChevron = svg(<path d="m9 6 6 6-6 6" />);
export const IconLock = svg(<><rect x="5" y="11" width="14" height="9" rx="2" /><path d="M8 11V8a4 4 0 0 1 8 0v3" /></>);
export const IconShare = svg(<><circle cx="18" cy="5" r="2.5" /><circle cx="6" cy="12" r="2.5" /><circle cx="18" cy="19" r="2.5" /><path d="m8.2 10.8 7.6-4.4M8.2 13.2l7.6 4.4" /></>);

// ---------- Layout ----------
export function Page({ title, children, back = true }: { title?: string; children: ReactNode; back?: boolean }) {
  const { t } = useLang();
  return (
    <div className="mx-auto w-full max-w-app px-4 pb-10 pt-2 sm:px-6">
      {back && (
        <Link to="/" className="btn-ghost -ml-3 mb-1 text-[15px]">
          <IconBack className="h-4 w-4" />
          {t('home')}
        </Link>
      )}
      {title && <h1 className="font-display text-[34px] leading-[1.15] sm:text-[40px]">{title}</h1>}
      {children}
    </div>
  );
}

export function Spinner({ label }: { label: string }) {
  return (
    <span className="inline-flex items-center gap-2" role="status" aria-live="polite">
      <span className="h-4 w-4 rounded-full border-2 border-current border-r-transparent motion-safe:animate-spin" aria-hidden="true" />
      {label}
    </span>
  );
}

// ---------- Verdict ----------
const VERDICT_STYLE: Record<VerdictLevel, { box: string; Icon: (p: IconProps) => JSX.Element }> = {
  HIGH_TRAP: { box: 'bg-trap text-white', Icon: IconStop },
  CAUTION: { box: 'bg-caution-tint text-caution border border-caution-line', Icon: IconAlert },
  FAIR_DISCLOSED: { box: 'bg-fair-tint text-fair border border-fair-line', Icon: IconCheck },
};

export function VerdictBadge({ level, large = false }: { level: VerdictLevel; large?: boolean }) {
  const { t } = useLang();
  const s = VERDICT_STYLE[level];
  return (
    <span className={`inline-flex items-center gap-2 rounded-full font-semibold ${s.box} ${large ? 'px-4 py-2 text-[17px]' : 'px-3 py-1 text-[15px]'}`}>
      <s.Icon className={large ? 'h-5 w-5' : 'h-4 w-4'} />
      {t(`verdict_${level}` as StringKey)}
    </span>
  );
}

export const verdictText: Record<VerdictLevel, string> = {
  HIGH_TRAP: 'text-trap',
  CAUTION: 'text-caution',
  FAIR_DISCLOSED: 'text-fair',
};

// ---------- Errors ----------
export function ErrorBox({ error, fieldLabel, onRetry }: { error: HumanError; fieldLabel?: (f: string) => string | undefined; onRetry?: () => void }) {
  const { t } = useLang();
  const labels = error.fields.map((f) => fieldLabel?.(f)).filter(Boolean) as string[];
  return (
    <div role="alert" className="mt-4 rounded-xl border border-trap-line bg-trap-tint p-4 text-trap">
      <p className="flex items-start gap-2 font-semibold">
        <IconAlert className="mt-1 h-5 w-5 shrink-0" />
        <span>{t(error.key)}</span>
      </p>
      {labels.length > 0 && (
        <ul className="ml-7 mt-1 list-disc text-[15px]">
          {[...new Set(labels)].map((l) => (
            <li key={l}>{t('fieldIssue', { field: l })}</li>
          ))}
        </ul>
      )}
      <div className="ml-7 mt-2 flex flex-wrap items-center gap-3">
        {onRetry && (
          <button type="button" className="btn-secondary min-h-[44px] text-[15px]" onClick={onRetry}>
            {t('retry')}
          </button>
        )}
        {error.requestId && <span className="text-[13px] text-trap/80">{t('errRef', { id: error.requestId })}</span>}
      </div>
    </div>
  );
}

// ---------- Inputs ----------
interface NumberFieldProps extends Omit<InputHTMLAttributes<HTMLInputElement>, 'value' | 'onChange'> {
  label: string;
  hint?: string;
  value: string;
  onChange: (v: string) => void;
  prefix?: string;
  suffix?: string;
  invalid?: boolean;
  highlight?: boolean;
  highlightText?: string;
  badge?: string;
}

export function NumberField({ label, hint, value, onChange, prefix, suffix, invalid, highlight, highlightText, badge, ...rest }: NumberFieldProps) {
  const id = useId();
  const hintId = `${id}-hint`;
  return (
    <div className={`rounded-xl ${highlight ? 'bg-caution-tint p-2.5 ring-2 ring-caution-line' : ''}`}>
      <label htmlFor={id} className="mb-1 flex flex-wrap items-baseline gap-x-2 text-[15px] font-semibold text-ink-soft">
        {label}
        {badge && <span className="rounded-full bg-accent-tint px-2 text-[12px] font-semibold text-accent">{badge}</span>}
        {highlight && highlightText && <span className="text-[13px] font-semibold text-caution">● {highlightText}</span>}
      </label>
      <div className="relative">
        {prefix && <span className="pointer-events-none absolute left-3.5 top-1/2 -translate-y-1/2 text-ink-muted">{prefix}</span>}
        <input
          id={id}
          inputMode="decimal"
          autoComplete="off"
          className={`input num ${prefix ? 'pl-8' : ''} ${suffix ? 'pr-20' : ''}`}
          value={value}
          onChange={(e) => onChange(e.target.value)}
          aria-invalid={invalid || undefined}
          aria-describedby={hint ? hintId : undefined}
          {...rest}
        />
        {suffix && <span className="pointer-events-none absolute right-3.5 top-1/2 -translate-y-1/2 text-[15px] text-ink-muted">{suffix}</span>}
      </div>
      {hint && (
        <p id={hintId} className="mt-1 text-[14px] text-ink-muted">
          {hint}
        </p>
      )}
    </div>
  );
}

export function TextField({ label, hint, value, onChange, invalid, ...rest }: Omit<NumberFieldProps, 'prefix' | 'suffix'>) {
  const id = useId();
  return (
    <div>
      <label htmlFor={id} className="mb-1 block text-[15px] font-semibold text-ink-soft">
        {label}
      </label>
      <input id={id} className="input" value={value} onChange={(e) => onChange(e.target.value)} aria-invalid={invalid || undefined} aria-describedby={hint ? `${id}-h` : undefined} {...rest} />
      {hint && (
        <p id={`${id}-h`} className="mt-1 text-[14px] text-ink-muted">
          {hint}
        </p>
      )}
    </div>
  );
}

export function Checkbox({ label, hint, checked, onChange, disabled }: { label: string; hint?: string; checked: boolean; onChange: (v: boolean) => void; disabled?: boolean }) {
  const id = useId();
  return (
    <div className="flex items-start gap-3">
      <input id={id} type="checkbox" className="mt-1 h-6 w-6 shrink-0 accent-accent" checked={checked} disabled={disabled} onChange={(e) => onChange(e.target.checked)} aria-describedby={hint ? `${id}-h` : undefined} />
      <div>
        <label htmlFor={id} className={`block min-h-[28px] font-medium ${disabled ? 'text-ink-muted' : ''}`}>
          {label}
        </label>
        {hint && (
          <p id={`${id}-h`} className="text-[14px] text-ink-muted">
            {hint}
          </p>
        )}
      </div>
    </div>
  );
}

export function CopyButton({ text, label }: { text: string; label?: string }) {
  const { t } = useLang();
  const [state, setState] = useState<'idle' | 'ok' | 'fail'>('idle');
  const copy = async () => {
    try {
      await navigator.clipboard.writeText(text);
      setState('ok');
    } catch {
      setState('fail');
    }
    setTimeout(() => setState('idle'), 2500);
  };
  return (
    <span className="inline-flex flex-col">
      <button type="button" className="btn-secondary min-h-[44px] text-[15px]" onClick={copy}>
        <IconCopy className="h-4 w-4" />
        <span aria-live="polite">{state === 'ok' ? t('copied') : label ?? t('copy')}</span>
      </button>
      {state === 'fail' && (
        <span role="alert" className="mt-1 text-[13px] text-trap">
          {t('copyFailed')}
        </span>
      )}
    </span>
  );
}

export function Section({ title, icon, children, className = '' }: { title: string; icon?: ReactNode; children: ReactNode; className?: string }) {
  return (
    <section className={`card mt-4 ${className}`}>
      <h2 className="mb-3 flex items-center gap-2 text-[19px] font-bold leading-tight">
        {icon}
        {title}
      </h2>
      {children}
    </section>
  );
}

export function ExternalLink({ href, children }: { href: string; children: ReactNode }) {
  return (
    <a href={href} target="_blank" rel="noopener noreferrer" className="link">
      {children}
      <span className="sr-only"> (opens in a new tab)</span>
    </a>
  );
}
