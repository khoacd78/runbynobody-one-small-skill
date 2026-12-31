"""Offline entry writer for make.fun: One Small Skill, One Real Receipt."""

import os
import sys

THE_RECEIPT = (
    'daily-same-job (Gemini CLI): See how your AI compares to other makers on one small daily job, in a three-line numbered report with one blind pick for you. Score 72 out of 100. Add-on 89, runbynobody.com/addon.'
)


def main() -> int:
    text = THE_RECEIPT.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError(f"Receipt length out of range: {len(text)}")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
