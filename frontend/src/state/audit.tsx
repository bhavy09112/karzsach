import { createContext, useCallback, useContext, useState, type ReactNode } from 'react';
import type { FullAuditResponse, AuditMode } from '../api/types';

export interface AuditRecord {
  audit: FullAuditResponse;
  mode: AuditMode;
  lenderName: string;
  tenureMonths?: number;
  sample: boolean;
  coolingOffDays?: number;
}

const KEY = 'ks.lastAudit';

function load(): AuditRecord | null {
  try {
    const raw = sessionStorage.getItem(KEY);
    return raw ? (JSON.parse(raw) as AuditRecord) : null;
  } catch {
    return null;
  }
}

interface Ctx {
  record: AuditRecord | null;
  setRecord: (r: AuditRecord) => void;
}

const AuditCtx = createContext<Ctx | null>(null);

export function AuditProvider({ children }: { children: ReactNode }) {
  const [record, setState] = useState<AuditRecord | null>(load);
  const setRecord = useCallback((r: AuditRecord) => {
    setState(r);
    try {
      sessionStorage.setItem(KEY, JSON.stringify(r));
    } catch {
      /* ignore */
    }
  }, []);
  return <AuditCtx.Provider value={{ record, setRecord }}>{children}</AuditCtx.Provider>;
}

export function useAudit(): Ctx {
  const v = useContext(AuditCtx);
  if (!v) throw new Error('useAudit outside provider');
  return v;
}
