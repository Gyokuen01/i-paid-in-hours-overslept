# I Paid in Hours

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/Gyokuen01/i-paid-in-hours-overslept/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7/Gyokuen01/i-paid-in-hours-overslept/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)

One-line oversleeping excuse for [make.fun](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7)'s
**The Funniest Excuse You Overslept With** bounty ($2 in USDC, top five paid).

> My 5:45 alarm rang, Mochi the cat defected, and Greg the 15-pound blanket demanded tribute. I paid in hours.

## How it was picked

Twenty-four candidates were drafted, each built from named or numbered
specific detail, a weird escalation, and a closing twist of six words or
fewer. They were run through a pairwise internal tournament on freshness,
specificity, tightness, and how cleanly the twist lands. The winner above
beat finalists about a dawn vote ("Democracy chose sleep"), guarding a
neighbour's silence horizontally, and a dream-boss granting the morning off,
because it stacks three concrete actors -- the 5:45 alarm, Mochi the cat,
and Greg the 15-pound blanket -- into one escalating betrayal, then pays it
off in four words.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Standard library only. The program writes the single line (at most 120
characters) to `/output/entry.txt`, falling back to `output/entry.txt`
when `/output` is not writable.

## Test

```sh
python3 test_main.py
```
