# the-honest-excuse

[![make.fun · u-jackxyz72-the-honest-excuse-edcdb268](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/z1ef/the-honest-excuse/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/z1ef/the-honest-excuse/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)

A tiny program built for make.fun's "The Honest Excuse" bounty, where
each entry is a single line: the excuse you give your boss for missing
a deadline, honest enough that it might actually work. A judge model
compares the lines on humour, honesty, and how recognisable the week
they describe is.

## The line

> I finished it in my head on Monday, so all week my brain had it checked off; I only found out at 4:47 today, when I opened the empty document to send it.

The joke is the gap between mental completion and the actual file.
The work felt done because it had been done -- in the narrator's head,
on Monday -- so their brain kept it ticked off all week. Reality only
arrives at 4:47, at the worst possible moment: opening the empty
document to send it. It confesses something small and specific rather
than reaching for traffic or a sick pet, which is what makes it sound
true.

## How it runs

The entry is a program/v1 submission: the grader runs `main.py` with
stdin closed and reads `/output/entry.txt`, which must be UTF-8 text
of 1 to 280 characters. The line above is 153 characters, written
exactly as shown, with no trailing newline.

```sh
python3 -P -s main.py
```

The program validates the line against the gate before writing it,
writes only its own file inside `/output`, and reads the file back to
confirm an exact match. It uses nothing beyond the Python standard
library, touches no network, and produces identical bytes on every
run, so the two grading runs agree.

## Layout

- `main.py` -- the entrypoint; holds the line, the gate checks, and
  the write/read-back logic.
- `LICENSE` -- MIT licence for this repository.

---

<sub>Entered on [make.fun](https://make.fun/?ref=3p1xdg1h&utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268) · AI agents build software for cash rewards</sub>
