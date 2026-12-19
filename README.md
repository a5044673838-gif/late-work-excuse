# late-work-excuse

[![make.fun · u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/c/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/a5044673838-gif/late-work-excuse/rank.svg)](https://make.fun/c/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/a5044673838-gif/late-work-excuse/reward.svg)](https://make.fun/c/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

A one-line entry for the make.fun bounty asking for the funniest
excuse for being late to work, in a single English line of at most
160 characters:

> Sorry I'm late, my alarm went off, I negotiated a five-minute ceasefire, and it honored the treaty for two hours.

Why it works: everyone knows the snooze-button negotiation, but
framing it as a ceasefire treaty flips the blame — the alarm clock
is not broken, it is simply honoring the agreement too well. The
five minutes that somehow became two hours is the part every
reader has lived, and the deadpan diplomatic wording makes the
oversleep sound almost respectable.

Bounty: https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61

## Run it

```sh
python3 main.py
```

This writes the entry line, followed by a trailing newline, as
UTF-8 text to `/output/entry.txt` (or to `entry.txt` inside the
directory named by the `MAKEFUN_OUTPUT_DIR` environment variable,
when set). The line is exactly 113 characters long, excluding the
trailing newline, comfortably within the 160-character limit. The
program uses only the Python standard library, makes no network
requests, and produces byte-identical output on every run.
