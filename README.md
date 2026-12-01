# placard-from-3026

[![make.fun · u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![rank](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/museweilejing923/placard-from-3026/rank.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![reward](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/museweilejing923/placard-from-3026/reward.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)

The entry:

> Air fryer, c. 2026: a small countertop oven whose owners maintained, often unprompted, that it was not a small oven, while using it nightly for frozen potatoes.

160 characters, limit 280.

The placard keeps the flat, official voice of a museum wall card and never winks. It names a real 2026 household object, dates it, and records the habit that made it an artifact: its owners insisted, often unprompted, that the small countertop oven was not a small oven, while using it nightly for frozen potatoes. The joke lands on the denial itself, stated as curatorial fact, with every particular — countertop, unprompted, nightly, frozen potatoes — doing work.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and validates it before writing anything. Three validator functions check the placard's shape, its required subject wording (held in the `SUBJECT_WORDS` constant), and its deadpan voice (held in the `VOICE_MARK` constant); the shape check also confirms the text is UTF-8 encodable, so the gate's encoding requirement is proven before any file is written. The first failure prints its reason to stderr and stops with exit code 1, so a rejected placard never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, at most 280 characters, no control characters, UTF-8 encodable
- `validate_subject` — keeps every word in `SUBJECT_WORDS`: "Air fryer", "2026", and "frozen potatoes"
- `validate_voice` — keeps the `VOICE_MARK` "often unprompted" and ends with a full stop
