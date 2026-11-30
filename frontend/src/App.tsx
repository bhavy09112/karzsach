import { lazy, Suspense, useEffect, useState } from 'react';
import { HashRouter, Link, Route, Routes, useLocation } from 'react-router-dom';
import { LangProvider, useLang } from './i18n/lang';
import { AuditProvider } from './state/audit';
import Home from './screens/Home';
import { IconShield } from './components/ui';

const Checkout = lazy(() => import('./screens/Checkout'));
const Result = lazy(() => import('./screens/Result'));
const Room = lazy(() => import('./screens/Room'));
const Kfs = lazy(() => import('./screens/Kfs'));
const LegalCheck = lazy(() => import('./screens/LegalCheck'));
const CoolingOff = lazy(() => import('./screens/CoolingOff'));
const FairnessIndex = lazy(() => import('./screens/FairnessIndex'));

function ScrollTop() {
  const { pathname } = useLocation();
  useEffect(() => {
    window.scrollTo(0, 0);
    const main = document.getElementById('main');
    main?.focus({ preventScroll: true });
  }, [pathname]);
  return null;
}

function OfflineBar() {
  const { t } = useLang();
  const [online, setOnline] = useState(typeof navigator === 'undefined' ? true : navigator.onLine);
  useEffect(() => {
    const on = () => setOnline(true);
    const off = () => setOnline(false);
    window.addEventListener('online', on);
    window.addEventListener('offline', off);
    return () => {
      window.removeEventListener('online', on);
      window.removeEventListener('offline', off);
    };
  }, []);
  if (online) return null;
  return (
    <div role="status" className="bg-caution-tint px-4 py-2 text-center text-[15px] font-semibold text-caution">
      {t('offline')}
    </div>
  );
}

function Header() {
  const { t, lang, setLang } = useLang();
  return (
    <header className="sticky top-0 z-20 border-b border-line/80 bg-paper/95 backdrop-blur supports-[backdrop-filter]:bg-paper/85">
      <div className="mx-auto flex h-[60px] max-w-app items-center justify-between px-4 sm:px-6">
        <Link to="/" className="flex items-baseline gap-2 rounded-md" aria-label="KarzSach home">
          <span className="font-display text-[24px] leading-none text-ink">KarzSach</span>
          <span className="font-display text-[19px] leading-none text-accent" lang="hi">
            कर्ज़ सच
          </span>
        </Link>
        <button
          type="button"
          onClick={() => setLang(lang === 'en' ? 'hi' : 'en')}
          className="min-h-[44px] rounded-full border border-ink/20 bg-card px-4 text-[15px] font-semibold text-ink hover:border-ink/40"
          aria-label={t('langToggleLabel')}
          lang={lang === 'en' ? 'hi' : 'en'}
        >
          {t('langToggle')}
        </button>
      </div>
    </header>
  );
}

function Footer() {
  const { t } = useLang();
  return (
    <footer className="mx-auto mt-6 max-w-app border-t border-line px-4 pb-10 pt-5 text-[14px] text-ink-muted sm:px-6">
      <p className="flex items-start gap-2">
        <IconShield className="mt-0.5 h-4 w-4 shrink-0 text-accent" />
        <span>{t('disclaimer')}</span>
      </p>
      <p className="mt-3">{t('footerNote')}</p>
    </footer>
  );
}

function Fallback() {
  const { t } = useLang();
  return (
    <div className="mx-auto max-w-app px-4 py-10 sm:px-6" role="status" aria-live="polite">
      <div className="ks-skeleton h-9 w-2/3" />
      <div className="ks-skeleton mt-4 h-40 w-full" />
      <span className="sr-only">{t('loading')}</span>
    </div>
  );
}

function Shell() {
  const { t } = useLang();
  return (
    <>
      <a href="#main" className="sr-only focus:not-sr-only focus:absolute focus:left-3 focus:top-3 focus:z-50 focus:rounded-lg focus:bg-card focus:p-3">
        {t('skipToContent')}
      </a>
      <Header />
      <OfflineBar />
      <ScrollTop />
      <main id="main" tabIndex={-1} className="outline-none">
        <Suspense fallback={<Fallback />}>
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/checkout" element={<Checkout />} />
            <Route path="/kfs" element={<Kfs />} />
            <Route path="/check" element={<LegalCheck />} />
            <Route path="/result" element={<Result />} />
            <Route path="/room/:id" element={<Room />} />
            <Route path="/cooling-off" element={<CoolingOff />} />
            <Route path="/index" element={<FairnessIndex />} />
            <Route path="*" element={<Home />} />
          </Routes>
        </Suspense>
      </main>
      <Footer />
    </>
  );
}

export default function App() {
  return (
    <LangProvider>
      <AuditProvider>
        <HashRouter>
          <Shell />
        </HashRouter>
      </AuditProvider>
    </LangProvider>
  );
}
