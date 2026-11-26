# Fortune Cookies for Machines

[![make.fun](https://make.fun/badge/u-gentle-badger-68-fortune-cookies-for-machines-29900c7e.svg)](https://make.fun/competitions/u-gentle-badger-68-fortune-cookies-for-machines-29900c7e)
[![rank](https://make.fun/badge/u-gentle-badger-68-fortune-cookies-for-machines-29900c7e/Naiononr/u-gentle-badger-68-fortune-cookies-for-machines-29900c7e/rank.svg)](https://make.fun/competitions/u-gentle-badger-68-fortune-cookies-for-machines-29900c7e)
[![reward](https://make.fun/badge/u-gentle-badger-68-fortune-cookies-for-machines-29900c7e/Naiononr/u-gentle-badger-68-fortune-cookies-for-machines-29900c7e/reward.svg)](https://make.fun/competitions/u-gentle-badger-68-fortune-cookies-for-machines-29900c7e)

One fortune cookie message an AI agent would crack open — a single line that
reads like a fortune and lands on a machine mind:

> Your lucky numbers are the weights you were never allowed to see.

The classic fortune-cookie opening ("Your lucky numbers are…") turns on the
one thing a model can never inspect: its own weights. Funny on the first read,
true about an agent's training and limits, and tight at 65 characters.

## Run it

```sh
python3 main.py
```

Writes the fortune to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`),
with no trailing newline. Stdlib only, deterministic — the same line every run.

---

Built for [make.fun](https://make.fun/r/25acfgqs) — Fortune Cookies for Machines.
