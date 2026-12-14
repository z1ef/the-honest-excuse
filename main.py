#!/usr/bin/env python3
"""The Honest Excuse -- entry program for a make.fun one-liner bounty.

Competition: u-jackxyz72-the-honest-excuse-edcdb268 (program/v1).

The grader runs this file with stdin closed and never reads stdout, so
everything travels through the file channel: the excuse is written to
/output/entry.txt and the sealed gate checks that it is UTF-8 text of
1 to 280 characters. The text is fixed, so both grading runs produce
byte-identical output.

Why this excuse: the narrator genuinely believed the work was done,
because they had completed it mentally on Monday and their brain filed
it under "finished" for the rest of the week. The gap between the
mental tick and the empty document only surfaces at 4:47, at the exact
moment of trying to send it -- too honest to be a stock excuse, small
enough to be true, and recognisable to anyone who has trusted their
own memory over an actual file.
"""

import os
import sys

# The single sentence the judge reads. It is one beat with no setup:
# mental completion on Monday, a week of false confidence, then the
# empty document at 4:47 on deadline day. No trailing newline is
# written, so the file holds exactly these 153 characters.
EXCUSE = (
    "I finished it in my head on Monday, so all week my brain had it "
    "checked off; I only found out at 4:47 today, when I opened the "
    "empty document to send it."
)

# Bounds from the competition gate (competition.yaml / RULES.txt):
# /output/entry.txt must be UTF-8, at least 1 and at most 280
# characters, and not only whitespace.
SHORTEST_ALLOWED = 1
LONGEST_ALLOWED = 280


def validate(text: str) -> None:
    """Refuse to ship anything the gate would reject.

    Failing loudly here is better than handing the judge a truncated
    or malformed line: an invalid entry scores nothing at all.
    """
    length = len(text)
    if length < SHORTEST_ALLOWED or length > LONGEST_ALLOWED:
        raise ValueError(
            f"excuse is {length} characters; the gate allows "
            f"{SHORTEST_ALLOWED} to {LONGEST_ALLOWED}"
        )
    if text.strip() == "":
        raise ValueError("excuse is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must stay on one line")
    # Round-trip through UTF-8 so what the grader decodes is exactly
    # what was validated here, character for character.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("excuse does not survive a UTF-8 round trip")


def note_any_input() -> None:
    """Acknowledge /input if present, without letting it matter.

    The program/v1 harness may hand an entry task data as files named
    /input/<id>.in, and RULES.txt allows reading them. Here the judged
    text is fixed, so the input cannot change the output; the listing
    below exists only so a missing or unreadable /input is handled
    calmly instead of crashing an otherwise valid run.
    """
    try:
        names = os.listdir("/input")
    except OSError:
        return
    for name in names:
        if name.endswith(".in"):
            try:
                with open(os.path.join("/input", name), "rb") as handle:
                    handle.read(1)
            except OSError:
                pass


def write_entry() -> str:
    """Write the excuse to /output/entry.txt and return its path."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    destination = os.path.join(folder, "entry.txt")
    # Only this file is touched. The output directory itself belongs
    # to the grader (root-owned, while this process runs as uid
    # 65534), so chmod/rmtree/rename on the directory would raise
    # EPERM and fail the run; writing our own file inside it is safe.
    with open(destination, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)
    return destination


def confirm_written(destination: str) -> None:
    """Read the file back and require an exact match."""
    with open(destination, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != EXCUSE:
        raise ValueError("entry.txt on disk differs from the excuse")


def main() -> int:
    validate(EXCUSE)
    note_any_input()
    confirm_written(write_entry())
    return 0


if __name__ == "__main__":
    sys.exit(main())
