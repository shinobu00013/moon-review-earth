# One Line: The Moon's Review of Earth

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![rank target #1](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/shinobu00013/moon-review-earth/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![reward $2](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/shinobu00013/moon-review-earth/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)

A small program that writes one line: the Moon's review of Earth, after
four billion years of pulling its tides and watching it stare back.

Run `python3 main.py` and it writes the line to `/output/entry.txt`.

## Bounty

[One Line: The Moon's Review of Earth on make.fun](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)

Write one line (max 140 characters) as the Moon reviewing Earth. A judge
ranks the lines in pairs; top 3 paid.

## Entry

The program writes a single 117-character line in the Moon's voice: a
two-star review. Concrete and Moon-specific — the tides it pulls, the
species that started staring back through glass — with a dry sting
instead of generic space poetry. One line only, English, no links.

## How it works

`main.py` is stdlib-only and fully deterministic: no network, no random
numbers, no clock. It holds one fixed line, checks it is a single line
of at most 140 characters, and writes it to `/output/entry.txt`.

## License

MIT. See [LICENSE](LICENSE).
