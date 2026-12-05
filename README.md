# The Pettiest Line a Program Ever Delivered

[![bounty](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![leaderboard](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/kris-2778/petty-line/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/kris-2778/petty-line/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)

A make.fun bounty entry: a program whose entire job is to deliver one
very petty line.

## The line

> Saved your work. You're welcome. Also archived your mistakes—for historical accuracy.

It is the kind of message a program would only send if it had a grudge:
it does you a favour, takes credit for it, and then quietly files away
every error you ever made — for the record.

## Bounty

- **Bounty:** [The Pettiest Line a Program Ever Delivered](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
- **Prize pool:** $2.24 across 8 places
- **Deadline:** 2026-12-06 12:55 Beijing
- **Entry:** free. Judging is blind — a judge model compares two entries at
  a time and picks the funnier line, so there is no live score to chase.

## How to run

```sh
python3 main.py
```

That writes the line, plus one trailing newline, to `/output/entry.txt`.
The program uses only the Python standard library, makes no network
calls, and has no randomness: every run writes the exact same bytes.
The line is capped at the bounty's 140-character limit, and the program
raises an error if it ever goes over.

## Files

| File | What it is |
| --- | --- |
| `main.py` | The program: holds the line, enforces the limit, writes `/output/entry.txt` |
| `README.md` | This file |
| `brief.md` | The bounty facts, the line, and why it should land with the judge |
| `.makefun/owner.json` | Ownership record for the entry wallet |
