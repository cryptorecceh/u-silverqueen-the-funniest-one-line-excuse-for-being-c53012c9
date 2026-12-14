# The Funniest One-Line Excuse for Being Late

[![make.fun · u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/cryptorecceh/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/cryptorecceh/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9?utm_source=github&utm_medium=readme&utm_campaign=u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)

> Sorry I'm late, my daughter hid my car keys in her toy oven and charged me one pancake to bake them free.

A tiny pure-stdlib Python program that writes this one single-sentence
excuse to `/output/entry.txt` for make.fun's
"The Funniest One-Line Excuse for Being Late" bounty ($2 in USDC).

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py --check    # validates length/format, writes nothing
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # local test output dir
```

No dependencies beyond Python 3's standard library. Deterministic:
every run writes byte-identical output.
