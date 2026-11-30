import { useCallback, useEffect, useState } from 'react';
import { api } from '../api/client';
import { humanizeError, type HumanError } from '../api/errors';
import type { FairnessSummary } from '../api/types';
import { ErrorBox, IconChart, IconShield, Page } from '../components/ui';
import { useLang } from '../i18n/lang';
import { formatDateTime, formatINR, formatPct } from '../lib/format';

const pretty = (s: string) => s.replace(/_/g, ' ');

export default function FairnessIndex() {
  const { t, lang } = useLang();
  const [data, setData] = useState<FairnessSummary | null>(null);
  const [error, setError] = useState<HumanError | null>(null);

  const load = useCallback(async () => {
    setError(null);
    try {
      setData(await api.fairnessIndex());
    } catch (e) {
      setError(humanizeError(e));
    }
  }, []);

  useEffect(() => {
    void load();
  }, [load]);

  const k = data?.min_cell_size_k_anonymity ?? 5;

  return (
    <Page title={t('indexTitle')}>
      <p className="mt-2 text-ink-soft">{t('indexIntro')}</p>
      {error && <ErrorBox error={error} onRetry={() => void load()} />}

      {!data && !error && (
        <div className="mt-4 grid grid-cols-2 gap-3" role="status" aria-live="polite">
          <div className="ks-skeleton h-24" />
          <div className="ks-skeleton h-24" />
          <div className="ks-skeleton col-span-2 h-40" />
          <span className="sr-only">{t('loading')}</span>
        </div>
      )}

      {data && (
        <>
          <dl className="mt-4 grid grid-cols-2 gap-3">
            {[
              [t('realAudits'), data.total_real_audits],
              [t('excludedDemo'), data.excluded_demo_audits],
              [t('suppressed', { k }), data.suppressed_cells_count],
              [t('publicExamples'), data.verified_public_examples_count],
            ].map(([label, v]) => (
              <div key={String(label)} className="card p-4">
                <dt className="text-[14px] text-ink-muted">{label}</dt>
                <dd className="num font-display text-[34px] leading-tight">{v}</dd>
              </div>
            ))}
          </dl>

          <p className="mt-4 flex items-start gap-2 text-[15px] text-ink-soft">
            <IconShield className="mt-1 h-4 w-4 shrink-0 text-accent" />
            {t('kNote', { k })}
          </p>

          {data.total_real_audits === 0 || data.cells.length === 0 ? (
            <div className="card mt-4 text-center">
              <IconChart className="mx-auto h-8 w-8 text-ink-muted" />
              <h2 className="mt-2 text-[19px] font-bold">{t('indexEmptyTitle')}</h2>
              <p className="mt-1 text-ink-soft">{t('indexEmpty')}</p>
            </div>
          ) : (
            <div className="card mt-4 overflow-x-auto p-0">
              <table className="num w-full min-w-[560px] text-[14px]">
                <thead>
                  <tr className="border-b border-line text-left text-ink-muted">
                    <th scope="col" className="p-3 font-semibold">{t('cat')}</th>
                    <th scope="col" className="p-3 font-semibold">{t('tier')}</th>
                    <th scope="col" className="p-3 text-right font-semibold">{t('n')}</th>
                    <th scope="col" className="p-3 text-right font-semibold">{t('avgAdv')}</th>
                    <th scope="col" className="p-3 text-right font-semibold">{t('avgApr')}</th>
                    <th scope="col" className="p-3 text-right font-semibold">{t('medianHidden')}</th>
                    <th scope="col" className="p-3 text-right font-semibold">{t('kfsViol')}</th>
                  </tr>
                </thead>
                <tbody>
                  {data.cells.map((c) => (
                    <tr key={`${c.category}-${c.lender_tier}`} className="border-b border-line/60">
                      <th scope="row" className="p-3 text-left font-semibold capitalize">{pretty(c.category)}</th>
                      <td className="p-3 capitalize">{pretty(c.lender_tier)}</td>
                      <td className="p-3 text-right">{c.sample_count}</td>
                      {c.suppressed ? (
                        <td colSpan={4} className="p-3 text-right italic text-ink-muted">
                          {t('hiddenCell', { k })}
                        </td>
                      ) : (
                        <>
                          <td className="p-3 text-right">{formatPct(c.avg_advertised_rate_pct)}</td>
                          <td className="p-3 text-right font-semibold text-trap">{formatPct(c.avg_true_apr_pct)}</td>
                          <td className="p-3 text-right">{formatINR(c.median_hidden_cost_rupees)}</td>
                          <td className="p-3 text-right">{formatPct(c.kfs_violation_rate_pct)}</td>
                        </>
                      )}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}

          <p className="mt-4 text-[14px] text-ink-muted">{data.methodology_note}</p>
          <p className="mt-1 text-[13px] text-ink-muted">{t('updated', { time: formatDateTime(data.generated_at, lang) })}</p>
        </>
      )}
    </Page>
  );
}
