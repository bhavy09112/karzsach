import { useEffect, useRef, useState } from 'react';
import { api } from '../api/client';
import { useLang } from '../i18n/lang';
import { truncateAtSentence } from '../lib/format';
import { IconSpeaker, IconStop, Spinner } from './ui';

/**
 * "Hear it in Hindi": tries POST /tts/hindi (Amazon Polly neural on AWS / edge-tts locally) first;
 * when unavailable (offline, 502, or silent fallback under 4 KB) it falls back to speechSynthesis.
 */
export function HindiVoice({ text }: { text: string }) {
  const { t } = useLang();
  const [state, setState] = useState<'idle' | 'loading' | 'playing' | 'unavailable'>('idle');
  const audioRef = useRef<HTMLAudioElement | null>(null);
  const urlRef = useRef<string | null>(null);

  useEffect(
    () => () => {
      audioRef.current?.pause();
      if (urlRef.current) URL.revokeObjectURL(urlRef.current);
      if (typeof speechSynthesis !== 'undefined') speechSynthesis.cancel();
    },
    [],
  );

  const speakBrowser = (): boolean => {
    if (typeof speechSynthesis === 'undefined' || typeof SpeechSynthesisUtterance === 'undefined') return false;
    speechSynthesis.cancel();
    const u = new SpeechSynthesisUtterance(text);
    u.lang = 'hi-IN';
    u.rate = 0.95;
    const voice = speechSynthesis.getVoices().find((v) => v.lang?.toLowerCase().startsWith('hi'));
    if (voice) u.voice = voice;
    u.onend = () => setState('idle');
    u.onerror = () => setState('idle');
    speechSynthesis.speak(u);
    setState('playing');
    return true;
  };

  const stop = () => {
    audioRef.current?.pause();
    if (typeof speechSynthesis !== 'undefined') speechSynthesis.cancel();
    setState('idle');
  };

  const play = async () => {
    setState('loading');
    try {
      const blob = await api.hindiAudio(truncateAtSentence(text, 480));
      // The local server returns a ~1.6 KB silent frame when edge-tts is offline: treat as unavailable.
      if (blob.size < 4000) throw new Error('silent');
      if (urlRef.current) URL.revokeObjectURL(urlRef.current);
      urlRef.current = URL.createObjectURL(blob);
      const audio = new Audio(urlRef.current);
      audioRef.current = audio;
      audio.onended = () => setState('idle');
      await audio.play();
      setState('playing');
    } catch {
      if (!speakBrowser()) setState('unavailable');
    }
  };

  return (
    <div>
      {state === 'playing' ? (
        <button type="button" className="btn-secondary w-full" onClick={stop}>
          <IconStop className="h-5 w-5" />
          {t('hearStop')}
        </button>
      ) : (
        <button type="button" className="btn-secondary w-full" onClick={() => void play()} disabled={state === 'loading'}>
          {state === 'loading' ? (
            <Spinner label={t('hearHindi')} />
          ) : (
            <>
              <IconSpeaker className="h-5 w-5" />
              <span>{t('hearHindi')}</span>
            </>
          )}
        </button>
      )}
      {state === 'unavailable' && (
        <p role="status" className="mt-1 text-[14px] text-ink-muted">
          {t('hearUnavailable')}
        </p>
      )}
    </div>
  );
}
