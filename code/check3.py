"""Finite check of Lemma 6 of PROOF.md, mod 2.

Cells of the integer grid in [-R,R]^n that lie in the tube |x_1+...+x_n| <= 1,
|x_j| <= 1 (2 <= j <= D) play the role of the neighbourhood of W.  A relative
d-cycle in the tube "crosses" if it covers the unit cell at the centre of the
coordinates D+1..n an odd number of times, as the cycle z of Lemma 6 does.
The box is open: cells contained in a face of the box are not used.
With the colour rule no cycle carried by the allowed planes may cross.  The
argument of Lemma 6 with replaced coordinates R-1/2 and centre [0,1] works when
the replaced point leaves the tube, which holds if R - 1/2 - (D-1) > 1 and
R - 1/2 - 1 - 1 > 1, that is R > max(D + 1/2, 7/2).
Control: with all the coordinate planes a crossing cycle must exist.
"""
import itertools
import random
import sys


def fail(msg):
    print("FAIL:", msg)
    sys.exit(1)


def tube_cells(n, D, R):
    d = n - D
    cells = []
    for free in itertools.combinations(range(n), d):
        ranges = []
        for m in range(n):
            lim = 1 if 1 <= m < D else R
            ranges.append(range(-lim, lim) if m in free else range(-lim, lim + 1))
        for low in itertools.product(*ranges):
            if any(abs(low[q]) == R for q in range(n) if q not in free):
                continue                        # the cell lies in the boundary of the box
            s = sum(low)
            if s >= -1 and s + d <= 1:
                cells.append((free, low))
    return cells


def crossing(cells, n, D, R):
    """is there a relative cycle covering the central cell an odd number of times?"""
    centre = tuple(range(D, n))
    faces = {}
    piv = {}
    for free, low in cells:
        m = 0
        for i in free:
            rest = tuple(x for x in free if x != i)
            for v in (low[i], low[i] + 1):
                p = low[:i] + (v,) + low[i + 1:]
                if any(abs(p[q]) == R for q in range(n) if q not in rest):
                    continue
                m ^= 1 << (1 + faces.setdefault((rest, p), len(faces)))
        if free == centre and all(low[i] == 0 for i in centre):
            m |= 1                              # bit 0 records the covering number
        while m:
            h = m.bit_length() - 1
            if h == 0:
                return True                     # zero boundary, odd covering number
            if h in piv:
                m ^= piv[h]
            else:
                piv[h] = m
                break
    return False


def colouring(rng, n, R):
    kind = rng.randrange(3)
    col = {}
    main = rng.randrange(n)
    for q in range(n):
        others = [i for i in range(n) if i != q]
        fixed = main if q != main else rng.choice(others)
        for v in range(-R, R + 1):
            if kind == 0 or (kind == 1 and rng.random() < 0.3):
                col[q, v] = rng.choice(others)
            else:
                col[q, v] = fixed
    return col


def main():
    rng = random.Random(43)
    for n, D, R, reps in [(3, 2, 8, 300), (4, 2, 4, 100), (4, 3, 7, 100), (5, 3, 4, 100)]:
        if not R > max(D + 0.5, 3.5):
            fail("box too small")
        cells = tube_cells(n, D, R)
        if not crossing(cells, n, D, R):
            fail("control: no crossing cycle with all planes, n=%d D=%d" % (n, D))
        used = 0
        for _ in range(reps):
            col = colouring(rng, n, R)
            sub = []
            for free, low in cells:
                cs = {col[q, low[q]] for q in range(n) if q not in free}
                if len(cs) == 1 and cs.pop() in free:
                    sub.append((free, low))
            used = max(used, len(sub))
            if crossing(sub, n, D, R):
                fail("crossing cycle with the colour rule, n=%d D=%d" % (n, D))
        print("n=%d D=%d R=%d: %d cells in the tube, crossing cycle exists; %d coloured families "
              "(up to %d cells): none crosses" % (n, D, R, len(cells), reps, used))
    print("check3 OK")


if __name__ == "__main__":
    main()
