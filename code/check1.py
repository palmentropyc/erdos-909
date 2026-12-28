"""Finite check of the decomposition proposition (Proposition 5 of PROOF.md), mod 2.

A finite family of coordinate planes {x_Q = c}, |Q| = D, in a box of Z^n is
turned into a cubical complex.  Cycles relative to the boundary of the box that
are carried by the union of the planes are compared with the span of the
e_i-invariant cycles.  The two spaces must agree for families that satisfy the
colour rule.  Controls: families that break the rule, and D = 1, must give a
strict inclusion at least once.
"""
import itertools
import random
import sys


def fail(msg):
    print("FAIL:", msg)
    sys.exit(1)


def rank_and_kernel(rows):
    """rows: list of int bit masks (images of the basis vectors). Kernel as masks."""
    piv = {}
    ker = []
    for idx, r in enumerate(rows):
        comb = 1 << idx
        while r:
            h = r.bit_length() - 1
            if h in piv:
                pr, pc = piv[h]
                r ^= pr
                comb ^= pc
            else:
                piv[h] = (r, comb)
                break
        if r == 0:
            ker.append(comb)
    return len(piv), ker


def rank(vectors):
    piv = {}
    for r in vectors:
        while r:
            h = r.bit_length() - 1
            if h in piv:
                r ^= piv[h]
            else:
                piv[h] = r
                break
    return len(piv)


def cells_of(planes, n, size):
    """d-cells: tuples with entries (0,c) point c or (1,a) edge [a,a+1], 0<=a<size."""
    out = set()
    for Q, c in planes:
        free = [m for m in range(n) if m not in Q]
        val = dict(zip(Q, c))
        for a in itertools.product(range(size), repeat=len(free)):
            cell = [None] * n
            for q in Q:
                cell[q] = (0, val[q])
            for m, e in zip(free, a):
                cell[m] = (1, e)
            out.add(tuple(cell))
    return sorted(out)


def analyse(planes, n, size):
    """dimension of the relative cycles and of the span of the invariant ones."""
    cells = cells_of(planes, n, size)
    pos = {c: k for k, c in enumerate(cells)}
    faces = {}

    def bnd(cell):
        m = 0
        for i, (kind, a) in enumerate(cell):
            if kind:
                for v in (a, a + 1):
                    if 0 < v < size:            # faces in the boundary are dropped
                        f = cell[:i] + ((0, v),) + cell[i + 1:]
                        m ^= 1 << faces.setdefault(f, len(faces))
        return m

    images = [bnd(c) for c in cells]
    _, ker = rank_and_kernel(images)
    inv = []
    for i in range(n):
        orbits = {}
        for c in cells:
            if c[i][0] == 1:
                orbits.setdefault(c[:i] + c[i + 1:], []).append(c)
        keys = sorted(orbits)
        rows = []
        masks = []
        for k in keys:
            if len(orbits[k]) != size:
                continue
            m = 0
            v = 0
            for c in orbits[k]:
                m ^= images[pos[c]]
                v |= 1 << pos[c]
            rows.append(m)
            masks.append(v)
        _, kk = rank_and_kernel(rows)
        for comb in kk:
            v = 0
            t = 0
            while comb:
                if comb & 1:
                    v ^= masks[t]
                comb >>= 1
                t += 1
            inv.append(v)
    return len(ker), rank(inv)


def family(rng, n, D, size, count, rule):
    """random planes; rule True: every number at a coordinate has one colour."""
    colour = {}
    for q in range(n):
        for v in range(1, size):
            colour[q, v] = rng.choice([i for i in range(n) if i != q])
    planes = set()
    tries = 0
    while len(planes) < count and tries < 4000:
        tries += 1
        Q = tuple(sorted(rng.sample(range(n), D)))
        c = tuple(rng.randrange(1, size) for _ in Q)
        if rule:
            cols = {colour[q, v] for q, v in zip(Q, c)}
            if len(cols) != 1 or cols.pop() in Q:
                continue
        planes.add((Q, c))
    return sorted(planes)


def main():
    rng = random.Random(909)
    cases = [(3, 2, 5, 9, 150), (4, 2, 4, 14, 120), (4, 3, 4, 12, 80), (5, 2, 3, 14, 25), (5, 3, 3, 16, 40)]
    for n, D, size, count, reps in cases:
        nontrivial = 0
        largest = 0
        bad = 0
        for _ in range(reps):
            pl = family(rng, n, D, size, count, True)
            z, s = analyse(pl, n, size)
            if z != s:
                fail("rule holds but cycles %d, invariant span %d: %r" % (z, s, pl))
            nontrivial += z > 0
            largest = max(largest, z)
            z, s = analyse(family(rng, n, D, size, count, False), n, size)
            bad += z != s
        print("n=%d D=%d: %d families with the rule, equality in all (%d with cycles, largest space %d); "
              "without the rule: strict in %d" % (n, D, reps, nontrivial, largest, bad))
        if nontrivial == 0:
            fail("no family with cycles")
        if bad == 0:
            fail("control: no strict inclusion without the rule")
    strict = 0
    for _ in range(60):
        z, s = analyse(family(rng, 3, 1, 4, 5, True), 3, 4)
        strict += z != s
    print("control D=1 (rule holds): strict in %d of 60" % strict)
    if strict == 0:
        fail("control D=1")
    print("check1 OK")


if __name__ == "__main__":
    main()
