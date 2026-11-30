import { useEffect, useRef, useState } from 'react';
import { api, ApiError } from '../api/client';
import type { CoBuyerRoom } from '../api/types';

export type LiveMode = 'connecting' | 'sse' | 'poll';

const POLL_MS = 1500;

/**
 * Live co-buyer room state. Uses the server's SSE stream (local FastAPI) and falls back to polling
 * GET /co-buyer/room/{id} every 1.5 s when SSE is unavailable (e.g. the AWS HTTP API, which has no
 * stream route) or errors.
 */
export function useRoomLive(roomId: string | null, initial?: CoBuyerRoom | null) {
  const [room, setRoom] = useState<CoBuyerRoom | null>(initial ?? null);
  const [mode, setMode] = useState<LiveMode>('connecting');
  const [error, setError] = useState<unknown>(null);
  const lastUpdate = useRef<string>('');

  useEffect(() => {
    if (!roomId) return;
    let closed = false;
    let es: EventSource | null = null;
    let timer: ReturnType<typeof setInterval> | null = null;

    const accept = (r: CoBuyerRoom) => {
      const stamp = `${r.updated_at ?? ''}|${r.responses.length}`;
      if (stamp === lastUpdate.current) return;
      lastUpdate.current = stamp;
      setRoom(r);
      setError(null);
    };

    const poll = async () => {
      try {
        accept(await api.getRoom(roomId));
      } catch (e) {
        if (closed) return;
        setError(e);
        if (e instanceof ApiError && (e.status === 404 || e.status === 422) && timer) {
          clearInterval(timer);
          timer = null;
        }
      }
    };

    const startPolling = () => {
      if (closed || timer) return;
      setMode('poll');
      void poll();
      timer = setInterval(poll, POLL_MS);
    };

    if (typeof EventSource === 'undefined') {
      startPolling();
    } else {
      try {
        es = new EventSource(api.roomStreamUrl(roomId));
        const onData = (ev: MessageEvent) => {
          try {
            accept(JSON.parse(ev.data) as CoBuyerRoom);
            setMode('sse');
          } catch {
            /* ignore malformed frame */
          }
        };
        es.addEventListener('room_state', onData as EventListener);
        es.addEventListener('room_updated', onData as EventListener);
        es.onerror = () => {
          es?.close();
          es = null;
          startPolling();
        };
      } catch {
        startPolling();
      }
    }

    // If the stream has not delivered within 4 s, poll as well.
    const guard = setTimeout(() => {
      if (!lastUpdate.current) startPolling();
    }, 4000);

    return () => {
      closed = true;
      clearTimeout(guard);
      es?.close();
      if (timer) clearInterval(timer);
    };
  }, [roomId]);

  return { room, mode, error, setRoom };
}
