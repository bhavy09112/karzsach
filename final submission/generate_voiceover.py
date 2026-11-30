"""Generate KarzSach Demo Video narration clips and combined MP3 voiceover via Amazon Polly.

Uses the deployed AWS region (ap-southeast-2) neural voice `Kajal` (en-IN and hi-IN)
and concatenates the segments into `05_KarzSach_Voiceover.mp3`.
Run with:
    uv run --with boto3 --with "botocore[crt]" python "final submission/generate_voiceover.py"
"""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

import boto3

SEGMENTS: list[dict[str, str]] = [
    {
        "id": "01_problem",
        "lang": "en-IN",
        "text": (
            "Every day across India, shoppers tap 'Zero Percent No-Cost EMI' or accept loan sheets "
            "without time to check the fine print. With roughly 690 million active retail loan accounts "
            "and loans making up nearly 30 percent of RBI Ombudsman complaints, hidden costs hurt "
            "first-time borrowers most. We built KarzSach, live on the AWS Free Plan, to show the true "
            "cost before you tap accept."
        ),
    },
    {
        "id": "02_checkout_rekognition",
        "lang": "en-IN",
        "text": (
            "Here is KarzSach running live on Amazon CloudFront in ap-southeast-2, designed mobile-first "
            "for a 375-pixel screen with instant English and Hindi switching. Upload any checkout "
            "screenshot, and a presigned S3 upload triggers AWS Step Functions and Amazon Rekognition "
            "to extract the numbers automatically, followed by a deterministic conservation check in "
            "pure Python."
        ),
    },
    {
        "id": "03_true_apr",
        "lang": "en-IN",
        "text": (
            "On this 79,900 rupee phone marketed at zero percent for nine months, KarzSach reveals "
            "a true effective APR of 17.59 percent and 5,212 rupees in hidden cost: 4,000 rupees in "
            "lost instant discount, 353 rupees in processing fee with GST, and 859 rupees of GST on "
            "bank interest."
        ),
    },
    {
        "id": "04a_polly_and_dispute",
        "lang": "en-IN",
        "text": (
            "Borrowers can listen to the verdict in natural Hindi powered by Amazon Polly, generate "
            "a second-opinion link for a parent or friend, and copy a ready grievance letter citing "
            "exact RBI circulars."
        ),
    },
    {
        "id": "04b_hindi_sample",
        "lang": "hi-IN",
        "text": (
            "इस ऑफर की असली सालाना दर 17.59 प्रतिशत है, और छिपी लागत 5,212 रुपये है। "
            "स्वीकार करने से पहले सोचें।"
        ),
    },
    {
        "id": "05_kfs_pii_masking",
        "lang": "en-IN",
        "text": (
            "For loan sanction letters, KarzSach reads the Key Facts Statement PDF directly inside "
            "the browser. Personal identifiers like PAN and phone numbers are masked locally before "
            "any request leaves the phone. The engine checks all seven RBI disclosures and enforces the "
            "January 2026 prepayment charge ban strictly on floating-rate loans."
        ),
    },
    {
        "id": "06_dla_cooling_index",
        "lang": "en-IN",
        "text": (
            "Users can also check lenders against a 51-entry curated RBI registry backed by Amazon "
            "DynamoDB, download a cooling-off calendar reminder, and browse a privacy-safe Fairness "
            "Index where demo runs are excluded and categories stay hidden below five real audits."
        ),
    },
    {
        "id": "07_architecture_close",
        "lang": "en-IN",
        "text": (
            "Powered by S3, CloudFront, API Gateway, Lambda, DynamoDB, Step Functions, Rekognition, "
            "Polly, EventBridge, and Athena on the AWS Free Plan, with zero AI arithmetic. KarzSach "
            "is an educational screening aid — see the true cost before you tap accept."
        ),
    },
]


def synth_clip(polly_client, text: str, lang_code: str, out_path: Path) -> float:
    resp = polly_client.synthesize_speech(
        Text=text,
        OutputFormat="mp3",
        VoiceId="Kajal",
        Engine="neural",
        LanguageCode=lang_code,
    )
    out_path.write_bytes(resp["AudioStream"].read())
    probe = subprocess.run(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(out_path),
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

    for seg in SEGMENTS:
        clip_path = parts_dir / f"{seg['id']}.mp3"
        dur = synth_clip(polly, seg["text"], seg["lang"], clip_path)
        total_sec += dur
        print(f"{seg['id']}: {dur:.2f}s ({seg['lang']})")
        escaped = str(clip_path).replace("\\", "/")
        concat_list.append(f"file '{escaped}'")
        manifest_lines.append(f"{seg['id']}\t{dur:.3f}\t{clip_path}")

    list_file = parts_dir / "concat.txt"
    list_file.write_text("\n".join(concat_list) + "\n", encoding="utf-8")
    (parts_dir / "durations.tsv").write_text("\n".join(manifest_lines) + "\n", encoding="utf-8")

    combined_mp3 = out_dir / "05_KarzSach_Voiceover.mp3"
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(list_file),
            "-c:a",
            "libmp3lame",
            "-b:a",
            "192k",
            str(combined_mp3),
        ],
        check=True,
        capture_output=True,
    )
    print(f"Combined voiceover written: {combined_mp3} (total {total_sec:.2f}s)")


if __name__ == "__main__":
    main()
