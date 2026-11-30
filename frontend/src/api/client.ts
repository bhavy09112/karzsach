import type {
  ApiErrorBody,
  CoBuyerCreateRequest,
  CoBuyerRespondRequest,
  CoBuyerRoom,
  CoolingOffRequest,
  CoolingOffResponse,
  DlaSearchResponse,
  FairnessSummary,
  FullAuditResponse,
  OfferAuditInput,
  ScreenshotAuditRequest,
  ScreenshotAuditResponse,
  UploadUrlRequest,
  UploadUrlResponse,
} from './types';
import { findUnmaskedPii } from '../lib/scrub';

function resolveBase(): string {
  let raw: string | undefined;
  try {
    raw = import.meta.env?.VITE_API_BASE as string | undefined;
  } catch {
    raw = undefined;
  }
  if (!raw) {
    const proc = (globalThis as { process?: { env?: Record<string, string | undefined> } }).process;
    raw = proc?.env?.VITE_API_BASE;
  }
  return (raw || 'http://localhost:8000').replace(/\/+$/, '');
}

export const API_BASE = resolveBase();

export class ApiError extends Error {
  constructor(
    public status: number,
    public code: string,
    message: string,
    public requestId = '',
    public details: { field: string; issue: string }[] = [],
  ) {
    super(message);
    this.name = 'ApiError';
  }
}

const TIMEOUT_MS = 20000;

async function request<T>(path: string, init: RequestInit = {}): Promise<T> {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), TIMEOUT_MS);
  let res: Response;
  try {
    res = await fetch(`${API_BASE}${path}`, {
      ...init,
      signal: init.signal ?? controller.signal,
      headers: { ...(init.body ? { 'Content-Type': 'application/json' } : {}), ...(init.headers || {}) },
    });
  } catch (e) {
    const aborted = (e as Error)?.name === 'AbortError';
    throw new ApiError(0, aborted ? 'TIMEOUT' : 'NETWORK', 'Network error');
  } finally {
    clearTimeout(timer);
  }
  const text = await res.text();
  let body: unknown = null;
  try {
    body = text ? JSON.parse(text) : null;
  } catch {
    body = null;
  }
  if (!res.ok) {
    const err = (body as ApiErrorBody | null)?.error;
    throw new ApiError(res.status, err?.code || `HTTP_${res.status}`, err?.message || res.statusText, err?.request_id, err?.details || []);
  }
  return body as T;
}

/** Last line of defence: never send a body that still contains a PAN/Aadhaar-looking value. */
function guardedJson(payload: unknown): string {
  const hits = findUnmaskedPii(payload);
  if (hits.length) {
    throw new ApiError(400, 'PII_BLOCKED_LOCALLY', 'Blocked locally: looks like PAN/Aadhaar', '', hits.map((f) => ({ field: f, issue: 'pii' })));
  }
  return JSON.stringify(payload);
}

const post = async <T>(path: string, payload: unknown): Promise<T> => request<T>(path, { method: 'POST', body: guardedJson(payload) });

export const api = {
  health: () => request<{ status: string; mode: string; region: string; version: string }>('/health'),
  uploadUrl: (p: UploadUrlRequest) => post<UploadUrlResponse>('/upload-url', p),
  async putUpload(url: string, file: Blob, contentType: string): Promise<void> {
    let res: Response;
    try {
      res = await fetch(url, { method: 'PUT', body: file, headers: { 'Content-Type': contentType } });
    } catch {
      throw new ApiError(0, 'NETWORK', 'Upload failed');
    }
    if (!res.ok) {
      let code = 'UPLOAD_FAILED';
      try {
        code = ((await res.json()) as ApiErrorBody).error.code || code;
      } catch {
        /* S3 returns XML; keep generic code */
      }
      throw new ApiError(res.status, code, 'Upload failed');
    }
  },
  auditScreenshot: (p: ScreenshotAuditRequest) => post<ScreenshotAuditResponse>('/audit-screenshot', p),
  auditKfs: (p: OfferAuditInput) => post<FullAuditResponse>('/audit-kfs', p),
  dlaSearch: (q: string, limit = 10) =>
    request<DlaSearchResponse>(`/dla/search?q=${encodeURIComponent(q)}&limit=${limit}`),
  createRoom: (p: CoBuyerCreateRequest) => post<CoBuyerRoom>('/co-buyer/room', p),
  getRoom: (id: string) => request<CoBuyerRoom>(`/co-buyer/room/${encodeURIComponent(id)}`),
  respondRoom: (id: string, p: CoBuyerRespondRequest) =>
    post<CoBuyerRoom>(`/co-buyer/room/${encodeURIComponent(id)}/respond`, p),
  roomStreamUrl: (id: string) => `${API_BASE}/co-buyer/room/${encodeURIComponent(id)}/stream`,
  coolingOff: (p: CoolingOffRequest) => post<CoolingOffResponse>('/cooling-off', p),
  fairnessIndex: () => request<FairnessSummary>('/index'),
  /** Calls Amazon Polly on AWS or edge-tts locally; callers fall back to browser speechSynthesis on error. */
  async hindiAudio(text: string): Promise<Blob> {
    const res = await fetch(`${API_BASE}/tts/hindi`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: guardedJson({ text }),
    });
    if (!res.ok) throw new ApiError(res.status, 'TTS_UNAVAILABLE', 'tts');
    return res.blob();
  },
};
