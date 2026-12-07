# Best One Line of Python

[![Bounty](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/rizqi007/makefun-best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/rizqi007/makefun-best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

## The entry

A single line of Python that flattens a nested list of any depth — without ever naming a function. The trick is anonymous recursion: the outer lambda passes itself to the inner lambda as its first argument, so the inner lambda can call itself on every nested element. Each element is either recursed into (if it is a list) or wrapped in a one-item list, and a list comprehension stitches the pieces together. It is genuinely useful — deep-flattening shows up in real data-wrangling code — and it surprises because Python lambdas are famously unable to refer to themselves by name, yet here one does exactly that, by being handed itself.

```python
print((lambda f: f(f, [[1,[2,[3]]],4]))(lambda s, x: [y for i in x for y in s(s,i)] if isinstance(x,list) else [x]))
```

Run it and it prints:

```
[1, 2, 3, 4]
```
