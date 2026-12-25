[![make.fun](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd/ciqqqs-stack/makefun-dec25-life-review/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd/ciqqqs-stack/makefun-dec25-life-review/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-review-of-your-own-6b31f1fd)

# Funniest One-Line Review of Your Own Life in 2026

> ★★☆☆☆ — A daring solo performance: he set 47 alarms, slept through all of them, then announced the sequel, 'Starting Monday,' to an empty room.

143 characters (limit: 200).

## Why it works

It opens like a real film review — a two-star verdict and praise for a "daring solo performance" — then undercuts itself with one specific, damning detail: 47 alarms, all slept through. The turn lands on the sequel announcement, "Starting Monday," delivered to an empty room, so the self-roast ends on both procrastination and nobody caring. It reads aloud in one breath, with the pause before the final phrase doing the comic timing.

## How to run

```bash
python3 main.py
```

This validates the line (single line, non-empty, at most 200 characters, no wrapping quotes), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), and prints the line with its character count.

To run the tests:

```bash
python3 test_entry.py
```

## Files

- `main.py` — holds the `LINE` constant, validates it, and writes `entry.txt` to the output directory.
- `entry.txt` — the one-line review itself.
- `test_entry.py` — asserts the length/format constraints and runs `main.py` into a temporary directory.
- `.makefun/owner.json` — make.fun ownership record.
- `LICENSE` — MIT license.

## License

MIT — see [LICENSE](LICENSE).
