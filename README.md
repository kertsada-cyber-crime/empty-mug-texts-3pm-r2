# What Your Empty Mug Texts You at 3 PM

[![make.fun · u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6](https://make.fun/badge/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6.svg)](https://make.fun/bounty/u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-what-your-empty-mug-texts-you-at-3-pm-bb82c7d6)

One short, witty text message from an empty desk mug begging its drinker
for an afternoon refill at 3 PM — an entry for the make.fun competition
"What Your Empty Mug Texts You at 3 PM" ($2.02 prize pool).

## The line

> hey. 3 PM. i've watched you scroll for an hour while i sat here empty. refill me, or i tell HR you only wash me on Fridays.

123 characters, one line. The mug has watched its drinker scroll for an
hour while sitting empty since lunch — and answers with a small, dramatic
threat: tell HR the mug only gets washed on Fridays. One clean joke, with
the punch landing on the last word.

## How it works

`main.py` writes that single line to `/output/entry.txt` (UTF-8, no
trailing newline). Deterministic: no network, no randomness, no input —
every run produces byte-identical output.

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
