"""Generate natural male student narration for KarzSach via Amazon Polly Generative (`Arjun`).

Uses AWS Polly `generative` engine (`Arjun` in ap-southeast-2) in both en-IN and hi-IN,
adds natural breath pauses between segments, and writes `05_KarzSach_Voiceover.mp3`.
"""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import boto3

VOICE_ID = "Arjun"
ENGINE = "generative"

SEGMENTS: list[dict[str, str]] = [
    {
        "id": "01_problem",
        "lang": "en-IN",
        "text": (
            "Think about buying a new phone at a store counter. You see a big sticker: zero percent No-Cost EMI. "
            "Looks completely free, right? Here's the catch. "
            "Across India, around 690 million active retail loan accounts run on offers like this, and loans make up "
            "nearly 30 percent of all RBI Ombudsman complaints. "
            "So we built KarzSach, live on the AWS Free Plan, to show you what you're really paying... before you tap accept."
        ),
    },
    {
        "id": "02_checkout_rekognition",
        "lang": "en-IN",
        "text": (
            "Here's KarzSach running live on Amazon CloudFront in Sydney. It's built mobile-first for a phone screen, "
            "with instant switching between English and Hindi. "
            "Just upload a checkout screenshot. A presigned S3 upload kicks off AWS Step Functions and Amazon Rekognition "
            "to pull the numbers straight off the image... and our Python engine verifies the math deterministically, "
            "without asking an AI to guess numbers."
        ),
    },
    {
        "id": "03_true_apr",
        "lang": "en-IN",
        "text": (
            "Take this real 79,900 rupee phone advertised at zero percent for nine months. "
            "KarzSach computes the true effective APR... and it's 17.59 percent! "
            "That's 5,212 rupees in hidden extra cost: 4,000 rupees in instant discount you give up, "
            "353 rupees in processing fee with GST, and 859 rupees of GST on the bank's interest."
        ),
    },
    {
        "id": "04a_polly_and_dispute",
        "lang": "en-IN",
        "text": (
            "Now, spreadsheets don't help when you're rushed at a shop. One tap plays the verdict in natural Hindi via Amazon Polly... "
            "you can also generate a link to ask your parents or a friend before accepting, plus copy a ready grievance letter "
            "citing exact RBI circulars."
        ),
    },
    {
        "id": "04b_hindi_sample",
        "lang": "hi-IN",
        "text": (
            "इस ऑफर की असली सालाना दर 17.59 प्रतिशत है, और छिपी लागत 5,212 रुपये है। "
            "हाँ करने से पहले, एक बार ज़रूर सोचें।"
        ),
    },
    {
        "id": "05_kfs_pii_masking",
        "lang": "en-IN",
        "text": (
            "Checking a personal loan instead? Just drop in your Key Facts Statement PDF. "
            "The PDF stays right inside your browser. Sensitive details like PAN and phone numbers get masked on your device "
            "before anything goes to the server. "
            "KarzSach checks all seven RBI disclosures, and applies the January 2026 prepayment charge ban... "
            "accurately to floating-rate loans only."
        ),
    },
    {
        "id": "06_dla_cooling_index",
        "lang": "en-IN",
        "text": (
            "You can also look up lending apps in our 51-entry RBI registry on Amazon DynamoDB — "
            "and when an app isn't in our list, we say so honestly and link directly to RBI's own portal. "
            "Download a cooling-off calendar reminder, and browse our Fairness Index, where sample runs are excluded "
            "and categories stay hidden below five real audits."
        ),
    },
    {
        "id": "07_architecture_close",
        "lang": "en-IN",
        "text": (
            "Under the hood, it's all running on the AWS Free Plan: S3, CloudFront, API Gateway, Lambda, DynamoDB, Step Functions, "
            "Rekognition, Polly, EventBridge, and Athena — zero paid services, zero AI arithmetic. "
            "KarzSach is an educational screening aid. Know the true cost... before you tap accept."
        ),
    },
]


def synth_clip(polly_client, text: str, lang_code: str, raw_mp3: Path, padded_mp3: Path, pad_sec: float = 0.30) -> float:
    resp = polly_client.synthesize_speech(
        Text=text,
        OutputFormat="mp3",
        VoiceId=VOICE_ID,
        Engine=ENGINE,
        LanguageCode=lang_code,
    )
    raw_mp3.write_bytes(resp["AudioStream"].read())

    # Subtle 1.03x natural student pacing + gentle tail breath pause
    subprocess.run(
        [
            "ffmpeg", "-y",
            "-i", str(raw_mp3),
            "-af", f"atempo=1.03,apad=pad_dur={pad_sec}",
            "-c:a", "libmp3lame", "-b:a", "192k", "-ar", "44100",
            str(padded_mp3),
        ],
        check=True,
        capture_output=True,
    )
    probe = subprocess.run(
        [
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(padded_mp3),
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    return float(probe.stdout.strip())


def main() -> None:
    profile = os.getenv("AWS_PROFILE", "karzsach")
    region = os.getenv("AWS_REGION", "ap-southeast-2")
    session = boto3.Session(profile_name=profile, region_name=region)
    polly = session.client("polly")

    out_dir = Path(__file__).resolve().parent
    parts_dir = Path(os.environ["TEMP"]) / "karzsach_demo" / "voice_parts"
    parts_dir.mkdir(parents=True, exist_ok=True)

    concat_list = []
    manifest_lines = []
    total_sec = 0.0

    for i, seg in enumerate(SEGMENTS):
        raw_path = parts_dir / f"{seg['id']}_raw.mp3"
        clip_path = parts_dir / f"{seg['id']}.mp3"
        pad = 0.22 if seg["id"] == "04a_polly_and_dispute" else (0.15 if i == len(SEGMENTS) - 1 else 0.32)
        dur = synth_clip(polly, seg["text"], seg["lang"], raw_path, clip_path, pad_sec=pad)
        total_sec += dur
        print(f"{seg['id']}: {dur:.2f}s ({seg['lang']} | {VOICE_ID} {ENGINE})")
        escaped = str(clip_path).replace("\\", "/")
        concat_list.append(f"file '{escaped}'")
        manifest_lines.append(f"{seg['id']}\t{dur:.3f}\t{clip_path}")

    list_file = parts_dir / "concat.txt"
    list_file.write_text("\n".join(concat_list) + "\n", encoding="utf-8")
    (parts_dir / "durations.tsv").write_text("\n".join(manifest_lines) + "\n", encoding="utf-8")

    combined_mp3 = out_dir / "05_KarzSach_Voiceover.mp3"
    subprocess.run(
        [
            "ffmpeg", "-y",
            "-f", "concat", "-safe", "0", "-i", str(list_file),
            "-c:a", "libmp3lame", "-b:a", "192k",
            str(combined_mp3),
        ],
        check=True,
        capture_output=True,
    )
    print(f"Combined voiceover written: {combined_mp3} (total {total_sec:.2f}s)")


if __name__ == "__main__":
    main()
