[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/tungviperls-rgb/best-one-line-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/tungviperls-rgb/best-one-line-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

# Best One Line of Python

Entry for the [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) bounty.

## What it does

A single line of Python draws a 32-row Sierpinski triangle using nothing but one
bitwise test, golfed down to a boolean index: `'* '[x&y>0]`. The two-character
string `'* '` is indexed by the boolean `x&y>0` — `False` is index 0 (`'*'`) and
`True` is index 1 (`' '`). Since `x&y >= 0` always, `x&y>0` is `True` exactly for
blank cells, so a cell lights up exactly when `(x & y) == 0`. No recursion, no
triangle-drawing code, no lookup table — the fractal is hiding inside the `&`
operator, because Pascal's triangle mod 2 *is* a Sierpinski triangle.

Then the line checks its own work: it counts the stars it just printed and
announces `243 stars = 3^5`. That number is no coincidence — row `y` contains
`2^(5 - popcount(y))` stars, and summing over all 32 rows gives exactly `3^5`,
the signature of a fractal with dimension log 3 / log 2. The program proves its
own fractal math, in the same line that draws it.

## How the golf stays tight

The walrus `t:=` captures the whole picture once, so the star count reuses it
instead of redrawing it: `t.count('*')` reads straight off the string that was
just printed. The f-string then appends the self-check — `243 stars = 3^5` — to
the same line, so one `print` both draws the fractal and proves the count. Every
character earns its place: no variable is computed twice, no helper exists, and
the boolean index replaces a whole conditional expression with two characters.

## Run it

```sh
python3 main.py
```
