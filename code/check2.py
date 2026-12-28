"""Finite check of the counting used for the upper bound (Lemma 9 of PROOF.md).

The parameters t_0, t_1, ... are formal symbols, independent over Q, and the
numbers x are linear forms in them, so "rational" means "no t occurs".  At each
stage the new coordinates are chosen as dangerous as the construction allows:
as many as possible of the numbers x_m + i t + s(T0) are rational.  Then every
set of points is examined, and the number of rational heights
    h = x + i t + (sum of the other t in the set)
is compared with k (one index of 1..n omitted, colour = omitted index) and
with k+1 (no index omitted, colour 1).
Controls: without condition (*) the bound k must be broken, and k+1 is attained.
"""
import itertools
import random
import sys
from fractions import Fraction


def fail(msg):
    print("FAIL:", msg)
    sys.exit(1)


def add(*forms):
    out = {}
    for f in forms:
        for s, c in f.items():
            out[s] = out.get(s, 0) + c
    return {s: c for s, c in out.items() if c != 0}


def scale(f, c):
    return {s: c * v for s, v in f.items() if c * v != 0}


ONE = "1"


def is_rational(f):
    return all(s == ONE for s in f)


def t(a):
    return {a: Fraction(1)}


def subsets(items):
    items = list(items)
    for r in range(len(items) + 1):
        yield from itertools.combinations(items, r)


def allowed(xs, n, k, alpha):
    """condition (*): for each colour i and old T0 at most k rational, m != i."""
    for T0 in subsets(range(alpha)):
        s = add(*[t(b) for b in T0])
        for i in range(1, n + 1):
            hits = sum(is_rational(add(xs[m], scale(t(alpha), i), s))
                       for m in range(1, n + 1) if m != i)
            if hits > k:
                return False
    return True


def stage(rng, n, k, alpha, obey):
    best = None
    for _ in range(200):
        xs = {}
        i = rng.randrange(1, n + 1)
        T0 = [b for b in range(alpha) if rng.random() < 0.5]
        for m in range(1, n + 1):
            if rng.random() < 0.15:
                j = rng.randrange(1, n + 1)
                U = [b for b in range(alpha) if rng.random() < 0.5]
            else:
                j, U = i, T0
            xs[m] = add(scale(t(alpha), -j), scale(add(*[t(b) for b in U]), -1),
                        {ONE: Fraction(rng.randrange(1, 9), rng.randrange(1, 9))})
            if rng.random() < 0.2:
                xs[m] = add(xs[m], {"free%d_%d" % (alpha, m): Fraction(1)})
        if obey and not allowed(xs, n, k, alpha):
            continue
        hits = max(sum(is_rational(add(xs[m], scale(t(alpha), c), add(*[t(b) for b in V])))
                       for m in xs) for c in range(1, n + 1) for V in subsets(range(alpha)))
        if best is None or hits > best[0]:
            best = (hits, xs)
    if best is None:
        fail("no admissible choice found")
    return best[1]


def worst(points, colour, usable):
    """largest number of rational heights over all sets T of parameters."""
    top = 0
    alphas = sorted({a for a, _ in points})
    for T in subsets(alphas):
        if not T:
            continue
        cnt = 0
        for (a, m), x in points.items():
            if a in T and usable(m):
                others = add(*[t(b) for b in T if b != a])
                cnt += is_rational(add(x, scale(t(a), colour), others))
        top = max(top, cnt)
    return top


def run(rng, n, k, stages, obey):
    points = {}
    for a in range(stages):
        if a % 3 == 2:                                   # stage of the second kind
            for m in range(n + 1, n + k + 1):
                points[a, m] = add(scale(t(a), -rng.randrange(1, n + 1)), {ONE: Fraction(1, 3)})
        else:
            for m, x in stage(rng, n, k, a, obey).items():
                points[a, m] = x
    omit = max(worst(points, i, lambda m, i=i: m != i) for i in range(1, n + 1))
    full = worst(points, 1, lambda m: True)
    return omit, full


def main():
    rng = random.Random(1996)
    attained = False
    for n, k in [(3, 1), (4, 1), (5, 1), (4, 2), (5, 2), (5, 3)]:
        omit = full = 0
        for _ in range(6):
            a, b = run(rng, n, k, 4, True)
            omit, full = max(omit, a), max(full, b)
        if omit > k or full > k + 1:
            fail("n=%d k=%d: %d, %d" % (n, k, omit, full))
        attained |= full == k + 1
        c = max(run(rng, n, k, 4, False)[0] for _ in range(6))
        print("n=%d k=%d: one index omitted, at most %d; no index omitted, at most %d; "
              "without (*): %d" % (n, k, omit, full, c))
        if c <= k:
            fail("control: bound not broken without (*)")
    if not attained:
        fail("k+1 never attained: the test is too weak")
    print("check2 OK")


if __name__ == "__main__":
    main()
