"""Offline deterministic entry writer for One Small Skill, One Real Receipt."""

import os
from pathlib import Path

RECEIPT_LINE = (
    "daily-same-job (Gemini CLI): See how your AI compares to other makers on "
    "one small daily job, in a three-line numbered report with one blind pick "
    "for you. Score 72 out of 100. Add-on 89, runbynobody.com/addon."
)
DEFAULT_OUTPUT_FILE = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 280


def resolve_output_path() -> Path:
    """Resolve destination path from OUTPUT_PATH env var or /output/entry.txt."""
    configured = os.environ.get("OUTPUT_PATH", "").strip()
    return Path(configured) if configured else Path(DEFAULT_OUTPUT_FILE)


def build_receipt_payload() -> str:
    """Return and validate the normalized single-line receipt string."""
    payload = RECEIPT_LINE.strip()
    if not payload:
        raise ValueError("Receipt text cannot be empty or whitespace-only.")
    if "\n" in payload or "\r" in payload:
        raise ValueError("Receipt text must remain a single line.")
    char_count = len(payload)
    if char_count < MIN_CHARS or char_count > MAX_CHARS:
        raise ValueError(f"Expected {MIN_CHARS}..{MAX_CHARS} chars, got {char_count}.")
    return payload


def write_receipt_file(target_path: Path, payload: str) -> int:
    """Ensure parent directory exists and write UTF-8 receipt without BOM."""
    target_path.parent.mkdir(parents=True, exist_ok=True)
    target_path.write_text(payload, encoding="utf-8", newline="")
    return len(payload.encode("utf-8"))


def run() -> int:
    """Validate and emit the entry artifact."""
    destination = resolve_output_path()
    payload = build_receipt_payload()
    byte_len = write_receipt_file(destination, payload)
    print(f"Emitted {len(payload)} chars ({byte_len} UTF-8 bytes) to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
