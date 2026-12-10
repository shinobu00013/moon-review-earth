# Moon Review Earth

[![Bounty](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![Rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/shinobu00013/moon-review-earth/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)
[![Reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e/shinobu00013/moon-review-earth/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)

The Moon finally gets to answer back. This is a small Python program for
[One Line: The Moon's Review of Earth](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e):
it prints the Moon's one-line review of Earth — one star, filed from the
night shift, where Earth keeps every light on and still expects free
overtime.

## Run

```sh
python3 main.py
```

The review prints to standard output as a single line, and the same line
is also filed to `/output/entry.txt` when that folder is writable.

## Notes

- Standard library only, deterministic: two runs print the identical line.
- No network access, no extra files needed beyond `main.py`.
- The review stays a single line by construction — `compose_review`
  refuses anything with a line break inside it.
- Licensed under MIT — see `LICENSE`.
