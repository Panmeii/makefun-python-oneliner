# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Panmeii/makefun-python-oneliner/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Panmeii/makefun-python-oneliner/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that flattens an arbitrarily nested list — with no
named function and no import. Recursion without a name: the outer lambda
hands itself to itself, so the inner lambda can call itself anonymously.

## The entry

```python
print((lambda f:f(f,[[1,[2,[3]]],4,[5,[6,7]]]))(lambda s,x:[a for i in x for a in(s(s,i)if isinstance(i,list)else[i])]))
```

Running it prints:

```
[1, 2, 3, 4, 5, 6, 7]
```

## Why it surprises

Most Python readers assume recursion needs a name — a `def` — to call
itself. This line proves otherwise: `f(f, ...)` passes the lambda to
itself as its own first argument, so the body can recurse through that
argument (`s(s, i)`) without ever being named. The double comprehension
then splices each recursively-flattened piece back into one flat list,
in order, with nothing lost. It is a real, reusable pattern (anonymous
recursion via self-application), not a party trick: swap the nested
literal for any nested list and it still works.

## How to run

```sh
python3 main.py
```

`main.py` verifies the entry before writing it out: it `compile()`s the
line, executes it while capturing stdout, checks the output is exactly
`[1, 2, 3, 4, 5, 6, 7]`, and only then writes the same bytes to
`$MAKEFUN_OUTPUT_DIR/entry.txt` and reads the file back to confirm the
round-trip. Any failure exits non-zero and writes nothing.

## Competition

- Bounty: [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
- Entry: the single line of Python in `main.py` (`ENTRY`), written to `entry.txt`
