# Cat's Out-of-Office

[![Cat's Out-of-Office](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/c/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![Rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/tranquilnaturevista-code/cat-out-of-office/rank.svg)](https://make.fun/c/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![Reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/tranquilnaturevista-code/cat-out-of-office/reward.svg)](https://make.fun/c/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

Entry for the [make.fun bounty "Cat's Out-of-Office"](https://make.fun/c/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
($2, 8 paid places, free to enter).

One short line: the out-of-office auto-reply a cat sets up while its
human is away on vacation. The cat has taken over the house and the
inbox, and it manages both the same way it manages everything left on
a counter — by knocking it off to see what happens. Your email was
left on the counter.

## How it works

`main.py` is pure Python standard library. It writes the single line
(128 characters, well inside the 1–200 character gate) as UTF-8 text
to `/output/entry.txt`. Fully deterministic: every run produces
byte-identical output.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

Set `ENTRY_OUT` to write somewhere else for a local preview.
