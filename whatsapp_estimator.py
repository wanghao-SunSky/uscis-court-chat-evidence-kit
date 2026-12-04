#!/usr/bin/env python3
"""Local-only WhatsApp .zip / _chat.txt pre-flight estimator for USCIS & court filings.

Zero external dependencies. Computes SHA-256 checksum, active month span,
media attachment counts, PII pattern warnings, and estimated PDF page/MB size.
"""
from __future__ import annotations

import hashlib
import math
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path

IOS_RE = re.compile(r"^[\u200e\u200f\ufeff]*\[(\d{1,2}/\d{1,2}/\d{2,4}),\s+([^\]]+)\]\s+([^:]+):\s*(.*)$")
ANDROID_RE = re.compile(r"^[\u200e\u200f\ufeff]*(\d{1,2}/\d{1,2}/\d{2,4}),\s+([0-9: APMampm]+)\s+-\s+([^:]+):\s*(.*)$")
SSN_RE = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")
CARD_RE = re.compile(r"\b(?:\d[ -]*?){13,16}\b")
IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp"}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_chat_text(path: Path) -> tuple[str, int, int]:
    if path.suffix.lower() == ".zip":
        with zipfile.ZipFile(path, "r") as zf:
            names = zf.namelist()
            txt_candidates = [n for n in names if n.lower().endswith(".txt") and not n.startswith("__MACOSX/")]
            if not txt_candidates:
                raise SystemExit("No .txt chat transcript found inside ZIP archive.")
            text = zf.read(txt_candidates[0]).decode("utf-8", errors="replace")
            photos = sum(1 for n in names if Path(n).suffix.lower() in IMAGE_EXTS and not n.startswith("__MACOSX/"))
            audio = sum(1 for n in names if Path(n).suffix.lower() in {".opus", ".m4a", ".mp3"} and not n.startswith("__MACOSX/"))
            return text, photos, audio
    return path.read_text(encoding="utf-8", errors="replace"), 0, 0


def parse_month(date_str: str) -> str:
    parts = [int(p) for p in date_str.split("/")]
    year = parts[2] + 2000 if parts[2] < 100 else parts[2]
    month = parts[0] if parts[0] <= 12 else parts[1]
    return f"{year:04d}-{month:02d}"


def main() -> int:
    if len(sys.argv) != 2 or sys.argv[1] in {"-h", "--help"}:
        print("Usage: python3 whatsapp_estimator.py <WhatsApp-Chat.zip | _chat.txt>")
        return 2
    path = Path(sys.argv[1]).expanduser().resolve()
    if not path.is_file():
        print(f"File not found: {path}", file=sys.stderr)
        return 1

    digest = sha256_file(path)
    text, photos, audio = load_chat_text(path)
    senders: Counter[str] = Counter()
    months: Counter[str] = Counter()
    messages = 0
    ssn_hits = 0
    card_hits = 0

    for line in text.splitlines():
        m = IOS_RE.match(line) or ANDROID_RE.match(line)
        if m:
            messages += 1
            months[parse_month(m.group(1))] += 1
            senders[m.group(3).strip()] += 1
        ssn_hits += len(SSN_RE.findall(line))
        card_hits += len(CARD_RE.findall(line))

    full_pages = max(1, math.ceil(messages / 18) + math.ceil(photos / 3) + 1)
    sampled_pages = max(2, min(20, math.ceil(len(months) * 0.65) + 1))
    est_full_mb = round((full_pages * 0.14) + (photos * 0.18), 2)
    est_sampled_mb = round((sampled_pages * 0.14) + (min(photos, 24) * 0.12), 2)

    print(f"Source File     : {path.name} ({path.stat().st_size:,} bytes)")
    print(f"SHA-256         : {digest}")
    print(f"Messages Parsed : {messages:,}")
    print(f"Active Months   : {len(months)} ({min(months) if months else '-'} .. {max(months) if months else '-'})")
    print(f"Participants    : {', '.join(f'{k} ({v})' for k, v in senders.most_common(5))}")
    print(f"Media Bundled   : {photos} image(s), {audio} voice/audio note(s)")
    print(f"Full Dump Est.  : ~{full_pages} pages (~{est_full_mb} MB) -> {'PASS' if est_full_mb <= 12.0 else 'OVER 12 MB USCIS CAP'}")
    print(f"Timeline Sample : ~{sampled_pages} pages (~{est_sampled_mb} MB) -> {'PASS (<12 MB)' if est_sampled_mb <= 12.0 else 'NEEDS COMPRESSION'}")
    if ssn_hits or card_hits:
        print(f"PII Warning     : Detected {ssn_hits} SSN-like and {card_hits} card-like digit patterns — redact before filing!")
    print("\nBrowser-local PDF formatter (inline photos, Bates stamps, redaction): https://proofexhibit.com")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
