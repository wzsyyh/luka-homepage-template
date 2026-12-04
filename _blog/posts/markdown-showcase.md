---
title: What a Post Can Contain
date: 2026-02-01
tags: [meta, markdown]
description: A tour of the formatting available in posts — code, math, tables, and more.
---

Posts are written in markdown. This page shows the elements that are styled out of the box.

## Text

Regular paragraphs support **bold**, *italic*, ~~strikethrough~~, `inline code`, and [links](https://github.com/wzsyyh/luka-homepage-template).

> Block quotes are useful for a remark, an epigraph, or a note to the reader.

- Lists can be nested
    - like this
    - and this
- and mixed with numbered lists

1. First step
2. Second step

## Code

Fenced code blocks are highlighted in the browser. Long blocks scroll instead of stretching the page.

```python
def binary_search(xs, target):
    lo, hi = 0, len(xs)
    while lo < hi:
        mid = (lo + hi) // 2
        if xs[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo
```

## Math

Inline math such as $O(n \log n)$ sits in the text, and display math gets its own line:

$$
f(k) = \sum_{i=k}^{n} \binom{i}{k} g(i) \iff g(k) = \sum_{i=k}^{n} (-1)^{i-k} \binom{i}{k} f(i)
$$

## Tables

| Structure | Insert | Query |
| --- | --- | --- |
| Sorted array | $O(n)$ | $O(\log n)$ |
| Balanced tree | $O(\log n)$ | $O(\log n)$ |
