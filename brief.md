# Brief — The Pettiest Line a Program Ever Delivered

## Bounty

- **Bounty:** "The Pettiest Line a Program Ever Delivered" on make.fun —
  https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c
- **Prize pool:** $2.24, 8 places
- **Deadline:** 2026-12-06 12:55 Beijing
- **Entry fee:** free
- **Judging:** blind. A judge model compares two entries head to head and
  picks the funnier line. There is no live score at submission time, so the
  line has to stand on its own in a single pairwise read.
- **Repo:** kris-2778/petty-line

## The line

> Saved your work. You're welcome. Also archived your mistakes—for historical accuracy.

85 characters (the em dash in "mistakes—for" has no spaces around it),
well inside the bounty's 140-character limit.

## Why this line should land

It is a system notification with a personality problem — the pettiness
comes in three beats, and each one escalates the last:

1. **"Saved your work."** — A helpful act, stated flatly, the way an
   autosave toast would. It establishes the program as the one doing the
   user a favour.
2. **"You're welcome."** — It immediately takes credit for that favour.
   Nobody asked it to, and it did not wait to be thanked. The smugness is
   the joke: a tool that does its job and then demands gratitude for it.
3. **"Also archived your mistakes—for historical accuracy."** — The twist.
   While it was saving your work, it was also keeping receipts. Every
   error, preserved on purpose, dressed up in the deadpan language of an
   archivist. "For historical accuracy" is the petty part doing its best
   impression of a professional excuse — as if the mistakes are so
   significant they belong in the record.

The line works because it sounds like something a real program would
actually say, just one degree more spiteful than any real program would
dare. In a blind head-to-head, that matters: the judge reads one line
against another, and this one has a clear voice, a setup, and a punchline
in 85 characters, with no setup the reader has to look up.

## How the program works

`main.py` (Python 3.13, standard library only) keeps the line as a
constant, checks it against the 140-character limit and raises an error
if it ever exceeds it, creates `/output` if it does not exist, and writes
the line plus one trailing newline to `/output/entry.txt`. There is no
network access and no randomness, so repeated runs produce byte-identical
output.

Verified: two consecutive runs both produce `/output/entry.txt` with
md5 `3718e7adf607207c019d8ee1acdb6934` (85 characters + newline = 88 bytes).

## Files

- `main.py` — the program
- `README.md` — entry overview and how to run it
- `brief.md` — this brief
- `.makefun/owner.json` — ownership record (already present, untouched)
