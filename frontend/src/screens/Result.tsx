import { Link } from 'react-router-dom';
import type { PrepaymentStatus } from '../api/types';
import { AskSomeone } from '../components/AskSomeone';
import { HindiVoice } from '../components/HindiVoice';
import { RateCompare } from '../components/RateCompare';
import {
  CopyButton,
  ExternalLink,
  IconAlert,
  IconCheck,
  IconClock,
  IconDoc,
  IconSearch,
  IconShield,
  IconStop,
  Page,
  Section,
  VerdictBadge,
} from '../components/ui';
import { useLang } from '../i18n/lang';
import type { StringKey } from '../i18n/strings';
import { formatINR } from '../lib/format';
import { hiddenCostLines } from '../lib/payloads';
import { useAudit } from '../state/audit';

const PREPAY_STYLE: Record<PrepaymentStatus, { cls: string; Icon: typeof IconCheck }> = {
  ILLEGAL_TO_CHARGE: { cls: 'border-trap-line bg-trap-tint text-trap', Icon: IconStop },
  ALLOWED_IF_DISCLOSED: { cls: 'border-caution-line bg-caution-tint text-caution', Icon: IconAlert },
  VERIFY_LOAN_DATE: { cls: 'border-line bg-paper text-ink-soft', Icon: IconClock },
};

export default function Result() {
  const { t, lang } = useLang();
  const { record } = useAudit();

  if (!record) {
    return (
      <Page title={t('resultTitle')}>
        <div className="card mt-6 text-center">
          <p className="text-ink-soft">{t('noResult')}</p>
          <Link to="/" className="btn-primary mt-4">
            {t('startCheck')}
          </Link>
        </div>
      </Page>
    );
  }

  const { audit, sample, mode } = record;
  const m = audit.math;
  const rc = audit.rbi_compliance;
  const pv = rc.prepayment_verdict;
  const dla = audit.dla_check;
  const headline = lang === 'hi' ? audit.headline_hi : audit.headline_en;
  const lines = hiddenCostLines(audit);
  const embedded = m.cost_breakdown.emi_interest_component;
  const letter = lang === 'hi' && audit.dispute_kit.nodal_letter_hi ? audit.dispute_kit.nodal_letter_hi : audit.dispute_kit.nodal_letter_en;
  const shareText = [
    `KarzSach: ${headline}`,
    `${t('advertised')} ${m.advertised_annual_rate_pct}% → ${t('trueApr')} ${m.true_effective_apr_pct}%`,
    `${t('hiddenCost')}: ${formatINR(m.hidden_rupee_cost)}`,
    window.location.href.split('#')[0],
  ].join('\n');
  const PrepayIcon = PREPAY_STYLE[pv.status].Icon;

  return (
    <Page>
      {/* Hero */}
      <section className="card ks-rise mt-2" aria-labelledby="verdict-h">
        <div className="flex flex-wrap items-center gap-2">
          <VerdictBadge level={audit.verdict_level} large />
          {sample && <span className="rounded-full bg-caution-tint px-3 py-1 text-[13px] font-semibold text-caution">{t('sampleBadge')}</span>}
        </div>
        <h1 id="verdict-h" className="mt-3 text-[20px] font-bold leading-snug">
          {headline}
        </h1>
        <div className="mt-5">
          <RateCompare advertised={m.advertised_annual_rate_pct} trueApr={m.true_effective_apr_pct} hidden={m.hidden_rupee_cost} level={audit.verdict_level} loan={mode !== 'no_cost_emi'} />
        </div>

        <h2 className="eyebrow mt-6">{t('whereFrom')}</h2>
        <dl className="mt-2 divide-y divide-line">
          {lines.map((l) => (
            <div key={l.key} className="flex items-baseline justify-between gap-4 py-2.5">
              <dt className="text-ink-soft">{t((l.key === 'emi_excess_over_price' && mode !== 'no_cost_emi' ? 'cb_emi_excess_over_price_loan' : `cb_${l.key}`) as StringKey)}</dt>
              <dd className="num font-semibold">{formatINR(l.amount)}</dd>
            </div>
          ))}
          <div className="flex items-baseline justify-between gap-4 py-2.5">
            <dt className="font-bold">{t('total')}</dt>
            <dd className="num text-[19px] font-bold">{formatINR(m.hidden_rupee_cost)}</dd>
          </div>
        </dl>
        {mode === 'no_cost_emi' && embedded > 0 && (
          <p className="mt-2 rounded-lg bg-paper p-3 text-[14px] text-ink-soft">{t('embeddedInterest', { amount: formatINR(embedded) })}</p>
        )}
        <dl className="mt-3 grid grid-cols-2 gap-3 text-[14px]">
          <div>
            <dt className="text-ink-muted">{t('totalPaid')}</dt>
            <dd className="num text-[17px] font-semibold">{formatINR(m.total_paid_with_gst)}</dd>
          </div>
          <div>
            <dt className="text-ink-muted">{t('youGetEffectively')}</dt>
            <dd className="num text-[17px] font-semibold">{formatINR(m.net_disbursed_effective)}</dd>
          </div>
        </dl>

        <div className="mt-5 grid gap-2 sm:grid-cols-2">
          <HindiVoice text={audit.voice_script_hi} />
          <a className="btn-secondary w-full" href={`https://wa.me/?text=${encodeURIComponent(shareText)}`} target="_blank" rel="noopener noreferrer">
            {t('shareWhatsApp')}
          </a>
        </div>
      </section>

      <AskSomeone record={record} />

      {/* RBI compliance */}
      <Section title={t('rbiTitle')} icon={<IconShield className="h-5 w-5 text-accent" />}>
        <p className="text-ink-soft">
          {t('kfsScore')}: <span className="num font-bold text-ink">{rc.kfs_score}</span>
        </p>
        {rc.violations.length === 0 ? (
          <p className="mt-2 flex items-start gap-2 text-fair">
            <IconCheck className="mt-1 h-5 w-5 shrink-0" />
            {t('noViolations')}
          </p>
        ) : (
          <ul className="mt-3 grid gap-3">
            {rc.violations.map((v) => (
              <li key={v.code} className={`rounded-xl border p-3 ${v.severity === 'HIGH' ? 'border-trap-line bg-trap-tint' : 'border-caution-line bg-caution-tint'}`}>
                <p className={`flex items-center gap-1.5 text-[14px] font-bold ${v.severity === 'HIGH' ? 'text-trap' : 'text-caution'}`}>
                  {v.severity === 'HIGH' ? <IconStop className="h-4 w-4" /> : <IconAlert className="h-4 w-4" />}
                  {t(`sev_${v.severity}` as StringKey)}
                </p>
                <p className="mt-1 text-ink">{lang === 'hi' ? v.summary_hi : v.summary_en}</p>
                <p className="mt-1 text-[13px] text-ink-muted">
                  {v.rule_cite}
                  {v.rule_url && (
                    <>
                      {' · '}
                      <ExternalLink href={v.rule_url}>{t('readRule')}</ExternalLink>
                    </>
                  )}
                </p>
              </li>
            ))}
          </ul>
        )}
      </Section>

      {/* Prepayment */}
      <Section title={t('prepayTitle')} icon={<IconClock className="h-5 w-5 text-accent" />}>
        <p className={`flex items-center gap-2 rounded-xl border px-3 py-2 font-bold ${PREPAY_STYLE[pv.status].cls}`}>
          <PrepayIcon className="h-5 w-5 shrink-0" />
          {t(`prepay_${pv.status}` as StringKey)}
        </p>
        <p className="mt-3">{lang === 'hi' && pv.explanation_hi ? pv.explanation_hi : pv.explanation_en}</p>
        {pv.break_even_note && <p className="mt-2 text-[15px] text-ink-soft">{pv.break_even_note}</p>}
        <p className="mt-2 text-[13px] text-ink-muted">
          {pv.rule_cite}
          {pv.rule_url && (
            <>
              {' · '}
              <ExternalLink href={pv.rule_url}>{t('readRule')}</ExternalLink>
            </>
          )}
        </p>
        <p className="mt-2 border-l-2 border-line pl-3 text-[14px] text-ink-muted">{t('prepayFixedNote')}</p>
      </Section>

      {/* DLA */}
      <Section title={t('dlaTitle')} icon={<IconSearch className="h-5 w-5 text-accent" />}>
        <p className={`flex items-center gap-2 font-bold ${dla.status === 'VERIFIED_IN_CURATED_RBI_LIST' ? 'text-fair' : 'text-caution'}`}>
          {dla.status === 'VERIFIED_IN_CURATED_RBI_LIST' ? <IconCheck className="h-5 w-5" /> : <IconAlert className="h-5 w-5" />}
          {t(`dla_${dla.status}` as StringKey)}
        </p>
        {dla.matched_app && (
          <dl className="mt-2 grid gap-1 text-[15px]">
            <div>
              <dt className="inline text-ink-muted">{t('regulatedEntity')}: </dt>
              <dd className="inline font-semibold">{dla.matched_app.regulated_entity}</dd>
            </div>
            {dla.matched_app.gro_email && (
              <div>
                <dt className="inline text-ink-muted">{t('gro')}: </dt>
                <dd className="inline break-all">{dla.matched_app.gro_email}</dd>
              </div>
            )}
            <div>
              <dt className="inline text-ink-muted">{t('verifiedOn')}: </dt>
              <dd className="inline">{dla.matched_app.verified_on}</dd>
            </div>
          </dl>
        )}
        {(lang === 'hi' ? dla.warning_hi : dla.warning_en) && <p className="mt-2 text-[15px]">{lang === 'hi' ? dla.warning_hi : dla.warning_en}</p>}
        <p className="mt-2 text-[14px] text-ink-muted">{t('dlaAbsenceNote')}</p>
        <p className="mt-2">
          <ExternalLink href={dla.rbi_direct_check_url}>{t('rbiDirect')}</ExternalLink>
        </p>
      </Section>

      {/* Dispute kit */}
      <Section title={t('disputeTitle')} icon={<IconDoc className="h-5 w-5 text-accent" />}>
        <p className="text-[15px] text-ink-soft">{t('disputeIntro')}</p>
        <pre className="mt-3 max-h-72 overflow-auto whitespace-pre-wrap rounded-xl border border-line bg-paper p-3 font-sans text-[14px] leading-relaxed">{letter}</pre>
        <div className="mt-3 flex flex-wrap items-center gap-3">
          <CopyButton text={letter} />
          <ExternalLink href={audit.dispute_kit.rbi_cms_url}>{t('rbiCms')}</ExternalLink>
          <a className="link" href={`tel:${audit.dispute_kit.rb_ios_helpline}`}>
            {t('helpline')} {audit.dispute_kit.rb_ios_helpline}
          </a>
        </div>
        <p className="mt-3 text-[14px] text-ink-muted">{audit.dispute_kit.escalation_note}</p>
      </Section>

      {/* Schedule */}
      {m.schedule.length > 0 && (
        <details className="card mt-4">
          <summary className="flex min-h-[44px] items-center justify-between text-[19px] font-bold">
            {t('scheduleTitle')}
            <span aria-hidden="true" className="text-accent">
              +
            </span>
          </summary>
          <div className="mt-3 overflow-x-auto">
            <table className="num w-full min-w-[480px] text-right text-[14px]">
              <thead>
                <tr className="border-b border-line text-ink-muted">
                  <th scope="col" className="py-2 text-left font-semibold">{t('sch_month')}</th>
                  <th scope="col" className="py-2 font-semibold">{t('sch_emi')}</th>
                  <th scope="col" className="py-2 font-semibold">{t('sch_interest')}</th>
                  <th scope="col" className="py-2 font-semibold">{t('sch_gst')}</th>
                  <th scope="col" className="py-2 font-semibold">{t('sch_outflow')}</th>
                  <th scope="col" className="py-2 font-semibold">{t('sch_balance')}</th>
                </tr>
              </thead>
              <tbody>
                {m.schedule.map((r) => (
                  <tr key={r.month} className="border-b border-line/60">
                    <th scope="row" className="py-1.5 text-left font-normal">{r.month}</th>
                    <td>{formatINR(r.emi_base)}</td>
                    <td>{formatINR(r.interest_component)}</td>
                    <td>{formatINR(r.gst_on_interest)}</td>
                    <td className="font-semibold">{formatINR(r.total_monthly_outflow)}</td>
                    <td>{formatINR(r.closing_principal)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </details>
      )}

      <div className="mt-6 grid gap-3 sm:grid-cols-2">
        <Link to="/cooling-off" className="btn-secondary">
          <IconClock className="h-5 w-5" />
          {t('coolingOffCta')}
        </Link>
        <Link to="/" className="btn-primary">
          {t('newCheck')}
        </Link>
      </div>

      <p className="mt-6 text-[14px] text-ink-muted">{lang === 'hi' ? audit.disclaimer_hi : audit.disclaimer_en}</p>
    </Page>
  );
}
