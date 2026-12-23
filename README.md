# The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You

[![make.fun bounty](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/Totoiswanto23/alarm-clock-excuse-34c0137b/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b/Totoiswanto23/alarm-clock-excuse-34c0137b/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b)

A tiny pure-stdlib Python program for the make.fun bounty
[The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-alarm-34c0137b).

It writes one alarm-clock excuse line of at most 160 characters to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
validating the one-line cap before writing.

## Run

```sh
python3 main.py
# or, to a local folder:
MAKEFUN_OUTPUT_DIR=./test-output python3 main.py
cat ./test-output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
