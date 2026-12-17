# Your Wi-Fi Router Finally Confesses

> I die at every finale because you buried me behind the TV next to a fish tank and still call me weak.

The confession lands in one deadpan sentence: the timing is the worst possible movie-night moment, and the motive is a very specific grudge. Being buried behind a TV beside a fish tank, then called weak, gives the router a petty reason only it could have.

## Run

```bash
python3 main.py
```

This prints the line and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).

## Verify / troubleshooting

- The entry must stay exactly one non-empty line (101 characters, plus a trailing newline in the file). `main.py` validates this before writing and fails loudly instead of emitting a blank or multi-line entry.
- To test without touching `/output`, run `MAKEFUN_OUTPUT_DIR=/tmp/wifi-test2 python3 main.py`, then compare with `diff entry.txt /tmp/wifi-test2/entry.txt` — no output from `diff` means identical.
- A nested output path that does not exist yet is fine; the script creates parent directories automatically. If writing fails, check that the chosen `MAKEFUN_OUTPUT_DIR` is writable.

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/rinu2347-max/wifi-router-confession-2/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/rinu2347-max/wifi-router-confession-2/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
