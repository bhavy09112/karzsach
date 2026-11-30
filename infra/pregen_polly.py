#!/usr/bin/env python3
"""Pre-generate Hindi (hi-IN Kajal/Aditi) and Indian English (en-IN) verdict clips via Amazon Polly.

Uploads crisp MP3 voice clips to the KarzSach Data Lake / Static S3 bucket so the PWA
plays instant pre-cached regional voice explanations with zero runtime Polly latency.

Usage:
    python infra/pregen_polly.py --bucket <bucket-name> --region ap-southeast-2
    python infra/pregen_polly.py --local-dir ./backend/.local_data/polly_clips
"""

from __future__ import annotations

import argparse
import pathlib
import sys
from typing import Dict, List, Tuple

VOICE_CLIPS: List[Tuple[str, str, str, str]] = [
    (
        "trap_summary_hi.mp3",
        "hi-IN",
        "Kajal",
        "सावधान! शून्य प्रतिशत नो कॉस्ट ईएमआई में छुपा प्रोसेसिंग शुल्क, अठारह प्रतिशत जीएसटी और छूट का नुकसान जोड़कर असली वार्षिक ब्याज दर पच्चीस से पैंतीस प्रतिशत तक पहुँच सकती है। स्वीकार करने से पहले पूरा खर्च जांचें।",
    ),
    (
        "prepayment_illegal_hi.mp3",
        "hi-IN",
        "Kajal",
        "आरबीआई के जनवरी दो हजार छब्बीस के नियम के अनुसार, व्यक्तिगत फ्लोटिंग ब्याज ऋण पर समय से पहले भुगतान या फोरक्लोजर शुल्क और लॉक-इन अवधि अवैध हो सकती है। आप नोडल अधिकारी को लिखित शिकायत भेज सकते हैं।",
    ),
    (
        "dla_unlisted_hi.mp3",
        "hi-IN",
        "Aditi",
        "चेतावनी! यह लोन ऐप हमारी सत्यापित आरबीआई डिजिटल लेंडिंग ऐप सूची में नहीं मिला। कृपया केवाईसी दस्तावेज या संपर्क सूची साझा करने से पहले आरबीआई की आधिकारिक वेबसाइट पर जांच करें।",
    ),
    (
        "cooling_off_hi.mp3",
        "hi-IN",
        "Aditi",
        "आरबीआई डिजिटल लेंडिंग नियमों के तहत आपको ऋण स्वीकृति के बाद कूलिंग ऑफ अवधि मिलती है। इस अवधि के भीतर आप केवल मूलधन और आनुपातिक ब्याज लौटाकर बिना जुर्माने के बाहर निकल सकते हैं।",
    ),
    (
        "trap_summary_en.mp3",
        "en-IN",
        "Kajal",
        "Heads up! Foregone instant bank discounts, processing fees, and eighteen percent GST on EMI interest can push a zero percent No-Cost EMI offer above twenty-five percent true effective APR. Review the rupee breakdown before tapping accept.",
    ),
    (
        "prepayment_illegal_en.mp3",
        "en-IN",
        "Kajal",
        "Under the Reserve Bank of India Prepayment Charges Directions effective January 1, 2026, foreclosure penalties and lock-in clauses are prohibited on eligible floating-rate loans to individuals and micro or small enterprises.",
    ),
]


def synthesize_clip(polly_client, text: str, language_code: str, preferred_voice: str) -> bytes:
    """Synthesize MP3 audio via Amazon Polly, falling back from Neural Kajal to Standard Aditi/Raveena."""
    voice_candidates: Dict[str, List[Tuple[str, str]]] = {
        "hi-IN": [(preferred_voice, "neural"), ("Aditi", "standard")],
        "en-IN": [(preferred_voice, "neural"), ("Aditi", "standard"), ("Raveena", "standard")],
    }
    last_exc: Exception | None = None
    for voice_id, engine in voice_candidates.get(language_code, [(preferred_voice, "standard")]):
        try:
            response = polly_client.synthesize_speech(
                Text=text,
                OutputFormat="mp3",
                VoiceId=voice_id,
                LanguageCode=language_code,
                Engine=engine,
            )
            audio_stream = response.get("AudioStream")
            if audio_stream is not None:
                return audio_stream.read()
        except Exception as exc:  # pragma: no cover - AWS SDK fallback path
            last_exc = exc
            continue
    raise RuntimeError(f"Polly synthesis failed for {language_code}: {last_exc}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Pre-generate KarzSach Polly MP3 clips.")
    parser.add_argument("--bucket", help="Target S3 bucket name for audio/<clip> uploads.")
    parser.add_argument("--prefix", default="audio", help="S3 key prefix (default: audio).")
    parser.add_argument("--region", default="ap-southeast-2", help="AWS region (default: ap-southeast-2).")
    parser.add_argument("--local-dir", help="Optional local output directory to save MP3 clips.")
    parser.add_argument("--dry-run", action="store_true", help="Print planned clips without calling AWS.")
    args = parser.parse_args()

    if not args.bucket and not args.local_dir and not args.dry_run:
        parser.error("Provide --bucket, --local-dir, or --dry-run.")

    if args.dry_run:
        for filename, lang, voice, text in VOICE_CLIPS:
            print(f"[DRY-RUN] {filename} ({lang}, preferred={voice}, chars={len(text)})")
        return 0

    try:
        import boto3
    except ImportError:
        print("boto3 is required to run Polly synthesis. Install with: pip install boto3", file=sys.stderr)
        return 1

    polly = boto3.client("polly", region_name=args.region)
    s3 = boto3.client("s3", region_name=args.region) if args.bucket else None
    local_root = pathlib.Path(args.local_dir) if args.local_dir else None
    if local_root:
        local_root.mkdir(parents=True, exist_ok=True)

    for filename, lang, voice, text in VOICE_CLIPS:
        mp3_bytes = synthesize_clip(polly, text, lang, voice)
        if local_root:
            out_path = local_root / filename
            out_path.write_bytes(mp3_bytes)
            print(f"Saved {out_path} ({len(mp3_bytes)} bytes)")
        if s3 and args.bucket:
            key = f"{args.prefix.strip('/')}/{filename}"
            s3.put_object(
                Bucket=args.bucket,
                Key=key,
                Body=mp3_bytes,
                ContentType="audio/mpeg",
                CacheControl="public, max-age=604800",
            )
            print(f"Uploaded s3://{args.bucket}/{key} ({len(mp3_bytes)} bytes)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
