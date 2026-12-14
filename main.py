#!/usr/bin/env python3
"""Entry for make.fun bounty u-jackxyz72-the-honest-excuse-edcdb268.

program/v1 file channel: writes the one-line honest excuse to
/output/entry.txt. Deterministic, stdlib only, no network, and no
stdin/stdout use (stdin is closed at grading).
"""

import os

LINE = (
    "I finished it in my head on Monday, so all week my brain had it "
    "checked off; I only found out at 4:47 today, when I opened the "
    "empty document to send it."
)

# Gate (competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 280 characters, not only whitespace. The excuse is a single
# sentence with one beat: the narrator completed the work mentally
# on Monday, their brain treated it as done all week, and the truth
# surfaced only at 4:47 when the empty document was opened to send.
MIN_CHARS = 1
MAX_CHARS = 280


def check_line(line: str) -> None:
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(f"line is {len(line)} characters, outside the gate")
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # Prove the UTF-8 round trip so the grader reads exactly this line.
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("line does not round-trip as UTF-8")


def main() -> None:
    check_line(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    # Write only our own file; never chmod/rmtree/rename the output
    # directory itself (the grader runs as uid 65534 with a root-owned
    # /output, so touching the directory would fail with EPERM).
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and fail loudly on any mismatch rather than handing
    # the judge a truncated excuse.
    with open(output_path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("entry.txt does not match the excuse line")


if __name__ == "__main__":
    main()
