import { ApiError } from './client';
import type { StringKey } from '../i18n/strings';

export interface HumanError {
  key: StringKey;
  /** Field names (API names, e.g. "tenure_months") the server complained about. */
  fields: string[];
  requestId?: string;
}

/** Turn any thrown error into a translatable message key. Never exposes raw JSON. */
export function humanizeError(err: unknown, context: 'default' | 'upload' | 'room' = 'default'): HumanError {
  if (!(err instanceof ApiError)) return { key: 'err_server', fields: [] };
  const fields = err.details
    .map((d) => d.field.replace(/^body\.?/, '').split('.').pop() || '')
    .filter((f) => f && f !== 'body' && f !== 'pii');
  const allIssues = `${err.message} ${err.details.map((d) => d.issue).join(' ')}`.toLowerCase();
  const rid = err.requestId || undefined;

  switch (err.code) {
    case 'NETWORK':
      return { key: context === 'upload' ? 'err_upload' : 'err_network', fields: [] };
    case 'TIMEOUT':
      return { key: 'err_timeout', fields: [] };
    case 'PII_DETECTED':
    case 'PII_BLOCKED_LOCALLY':
      return { key: 'err_pii', fields, requestId: rid };
    case 'RATE_LIMITED':
      return { key: 'err_rate', fields: [] };
    case 'NOT_FOUND':
      return { key: context === 'room' ? 'roomNotFound' : 'err_not_found', fields: [], requestId: rid };
    case 'PAYLOAD_TOO_LARGE':
      return { key: 'err_too_large', fields: [] };
    case 'VALIDATION_ERROR':
      if (allIssues.includes('net disbursed') || allIssues.includes('upfront fees exceed')) return { key: 'err_net_negative', fields, requestId: rid };
      if (allIssues.includes('emi_amount must be')) return { key: 'err_emi_needed', fields: ['emi_amount'], requestId: rid };
      if (fields.includes('room_id')) return { key: 'roomNotFound', fields: [] };
      return { key: 'err_validation', fields, requestId: rid };
    case 'BAD_REQUEST':
      if (allIssues.includes('magic') || allIssues.includes('mime') || allIssues.includes('image')) return { key: 'err_bad_image', fields: [] };
      return { key: context === 'upload' ? 'err_upload' : 'err_validation', fields, requestId: rid };
    case 'UPLOAD_FAILED':
      return { key: 'err_upload', fields: [] };
    default:
      return { key: context === 'upload' ? 'err_upload' : 'err_server', fields: [], requestId: rid };
  }
}
