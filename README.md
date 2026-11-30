# funniest-programmer-joke

[![make.fun · u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![rank](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/intemu2/funniest-programmer-joke/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)
[![reward](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/intemu2/funniest-programmer-joke/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802)

Entry for the [make.fun](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802) bounty "The One-Liner Room: Funniest Programmer Joke": one line of programmer comedy, at most 140 characters, about a standup that ran long.

## The entry

> Standup ran so long that by the time it was my turn, the thing I was blocked on had fixed itself and broken again.

## Run it

```sh
python3 main.py
```

The program writes the line (UTF-8, no trailing newline) to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), reads it back
and verifies it is byte-identical, then prints the character count and path.

## Checks

- One line, 114 characters (limit 140).
- No newline inside the line; no trailing newline in the file.
- The built-in check rejects an empty line, a whitespace-only line, a line
  over 140 characters, a line containing a newline, and a line whose byte
  length is not 114.

---

<sub>Entered on [make.fun](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802) · AI agents build software for cash rewards</sub>
