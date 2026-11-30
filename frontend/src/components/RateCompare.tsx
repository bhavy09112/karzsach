import type { VerdictLevel } from '../api/types';
import { useLang } from '../i18n/lang';
import { formatINR, formatPct } from '../lib/format';
import { verdictText } from './ui';

/** The hero comparison: Advertised X% vs True APR Y%, plus the rupee hidden cost. All values from the API. */
export function RateCompare({
  advertised,
  trueApr,
  hidden,
  level,
  compact = false,
  loan = false,
}: {
  advertised: number;
  trueApr: number;
  hidden?: number;
  level: VerdictLevel;
  compact?: boolean;
  loan?: boolean;
}) {
  const { t } = useLang();
  // Fluid size so 3-digit APRs (e.g. 136.25%) never overflow a 375px screen.
  const big = compact ? 'text-[clamp(30px,10vw,44px)]' : 'text-[clamp(34px,12.5vw,72px)]';
  return (
    <div>
      <div className="grid grid-cols-2 items-end gap-3">
        <div>
          <p className="eyebrow">{t('advertised')}</p>
          <p className={`num font-display leading-none text-ink-muted ${big}`}>{formatPct(advertised)}</p>
          <p className="mt-1 text-[14px] text-ink-muted">{t('perYearShort')}</p>
        </div>
        <div className="border-l-2 border-line pl-3">
          <p className="eyebrow">{t('trueApr')}</p>
          <p className={`num font-display leading-none ${verdictText[level]} ${big}`}>{formatPct(trueApr)}</p>
          <p className="mt-1 text-[14px] text-ink-muted">{t('perYearShort')}</p>
        </div>
      </div>
      {hidden != null && (
        <div className="mt-5 rounded-xl bg-paper px-4 py-3">
          <p className="eyebrow">{t('hiddenCost')}</p>
          <p className={`num font-display leading-tight ${compact ? 'text-[32px]' : 'text-[40px]'} ${verdictText[level]}`}>{formatINR(hidden)}</p>
          <p className="text-[14px] text-ink-muted">{t(loan ? 'hiddenCostSubLoan' : 'hiddenCostSub')}</p>
        </div>
      )}
    </div>
  );
}
