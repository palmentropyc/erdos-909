# 909 working notes

Target: Kulesza 1996, Question 2 (and 3), perhaps the Conjecture.

## Idea (28 Dec, 04h), not yet written out or checked
- n sets A_1..A_n in R^2, stage alpha adds a_i = (x_i, t) with common new t (Anderson-Keisler / Kulesza).
- For S = [n] minus {i}: avoid Z^i x R e_i, Z^i = countable union of codim D planes in R^(n-1), D = k+1, complement of dim <= k.
- Needed: Y = R^n minus the union of the n cylinders has dim >= D (D >= 2). Kulesza had n=3, D=2 by Sitnikov (disjoint lines).
- Proof idea: if dim Y < D there is a compact L in the union carrying a nonzero class in H^(n-D), take L minimal (irreducible carrier).
  Baire + minimality: L is locally a plane on a dense open set O; O_i = part of type i; L_i = closure of O_i.
  Cantor-Bendixson induction: L_i is locally invariant under translation by e_i (generic forms: e_i is not parallel to planes of type j; the exit
  points of O_Z in a plane Z lie in a closed set of dim <= n-D-2, which does not separate), hence L_i is inside the cylinder of type i,
  so dim(L_i cap L_j) <= n-2D <= (n-D)-2; Mayer-Vietoris + minimality give L = L_i for one i; the shape of the box excludes that.
- General subadditive d: codim d_|S|+1 may be < D; not done.

## Corrected plan (28 Dec, 05h15)
The first idea (planes of generic direction, invariance of L_i) has a gap: planes contained in two cylinders let the pieces end in accumulations. Replaced by:
- all forbidden planes are coordinate planes {x_Q = c}, |Q| = D = k+1; every number at coordinate m has at most one colour, colour i never occurs at coordinate i, and a plane has one colour.
- cycles mod 2 (dual of Cech cohomology with compact supports) carried by these planes; slices P_i; Proposition: every cycle on a box is a sum of e_i-invariant cycles (Baire + one bad plane E of colour j, then the corrected cycle w is e_j-invariant, so 0).
- fewer than c planes: reduce to countably many (Cantor set with all coordinates distinct), so no CH.
- X = A_1 + ... + A_n + B, B = product of k further sets, gives dim X^r = k (r<n), k+1 (r>=n); n <= k+2 by grouping factors.

## Complete proof scheme (28 Dec, 05h45)
Exact words, p. 53 (page image read): "Question 2. Given k and n >> k, is there X such that dim X^r = k if r < n, and dim X^n > k? More specifically, is there a space X_n, for each n > 3, such that dim X_n^r = 1 if r < n and dim X_n^n = 2? Our example in Section 2 is X_3."
Theorem: for all k >= 1, n >= 2 there is X with dim X^r = k (1 <= r < n), = k+1 (all r >= n). ZFC.
1. Planes {x_Q=c}, |Q|=D=k+1, colour i not in Q; two planes with the same number at a common coordinate have the same colour.
2. H_e(F) = dual of H^e_c(F;F_2). Slices sigma^i_tau, P_i z = slice x I_i; P_i commute; Lambda = prod(1-P_i). z is a sum of invariant cycles iff Lambda z = 0.
3. Good boxes glue (Lambda with tau in the overlap). Bad set T, Baire: T in one plane E={x_Q=0} of colour j, tau_q<0. w=Lambda z:
   w=0 on {x_q<0}; w is e_q-invariant on {x_q>0}; on {x_q>0} the projection V along e_j of w between two slices is 0 (uses q' in Q, D>=2, colours); so w=0 there; w = eps[E], P_j w = 0, so eps=0.
4. Key lemma: m_1=x_1+...+x_n, m_j=x_j (2<=j<=D), L = intersection of partitions between m_j<=-delta and m_j>=delta in [-1,1]^n. tau near (1/2,...,1/2): P_I z vanishes near 0, z does not.
5. < c planes: a Polish set covered by < c coordinate planes is covered by countably many of them.
6. Heights: h = x + i t + sum of the other t's. Old points never rational; only the last block counts.
7. n < k+2: group the factors of the case k+2.

## Sources opened (28 Dec)
- Kulesza, Fund. Math. 150 (1996) 43-54: read in full; page 53 read as an image (exact words of Question 2 above).
- Kulesza, RIMS Kokyuroku 1188 (2001): text searched; its subject is nonseparable spaces (dim X_n = dim X_n^k = n); it lists the 1996 paper in the references and does not mention Question 2.
- van Mill, Pol, Topology Appl. 142 (2004) 31-48 (cites Kulesza 1996): searched for Kulesza, question, problem. 1-dimensional splintered X with dim X^n = n for all n; uses an idea of Kulesza; does not treat Question 2.
- Arhangel'skii, van Mill, Indag. Math. 29 (2018) 202-225: text searched; cites Anderson-Keisler and Kulesza 1990, not the 1996 paper.
- Fedorchuk, Ivanov, van Mill, Topology Appl. 153 (2006) 3265-3276: first page and text search; other subject (compact, infinite-dimensional).
- NOT opened: Kulesza, Levy, Matveev, "Some problems from George Mason University" (Open Problems in Topology II, 2007, 727-730); Pol, Torunczyk, "Topics in Dimension Theory" (2002, cites Kulesza 1996); Anderson-Keisler 1967 (quoted from Kulesza). Textbooks of dimension theory not opened: standard facts cited from memory and listed in PROOF.md section 6.
- Citing papers of Kulesza 1996 by OpenCitations/Crossref: only the 2002 survey and the 2004 paper.

## Searches
ops/COUNTED.md: no entry for 909. erdosproblemaday.com/report/909: 404. No submission on the site.
GitHub: ghprior 909, ghtree 909, ghname (dimension powers metrizable, Kulesza dimension, Anderson Keisler, dimension product separable, allowable sequences dimension, erdos 909, Sitnikov, strong Cantor manifold); code search 'Kulesza allowable', 'Kulesza "dim X^n"', 'Kulesza powers dimension separable': no answer to Question 2. Lean files on problem 909 itself: Anderson-Keisler, rjwalters/lean-genius, dumbjack/erdos-909-one-lean (the case n = 1). 1337isnot1337/solved-conjectures issues 3302, 3314 are about other questions of Kulesza (nonseparable spaces).
DataCite (Kulesza dimension powers; dimension powers metrizable spaces; subadditive sequence dimension powers; Anderson Keisler dimension; product dimension separable metric spaces), Crossref titles (three queries), web (four queries): nothing on Question 2.

## Failed attempts
- Planes in generic directions, one invariant part per direction, with uniqueness of the decomposition: wrong. Planes of colour i can converge to a plane of colour j, so the parts are not unique and their closures meet in dimension d. Replaced by the projections P_i and Lambda.
- First version of check3 used cells inside the faces of the box: with n=5, D=3, R=3 one such cell counted as a crossing cycle. The lemma uses the open box; without those cells no coloured family crosses, also for R=2 and 3.
- General increasing subadditive sequences, and Question 3: not obtained. For pairs of indices the planes would have codimension smaller than D, and Proposition 5 does not cover cycles of dimension smaller than that of the planes.

## Doubts
- The proof uses Cech cohomology facts (H1)-(H5) and commutation of the slices; Step 3 of Proposition 5 is the most delicate place (uses D >= 2, C1, C2).
- The 2007 list asks the case k = 1 again as Question 4 (known from public indexes, chapter not opened).

## The 2007 list (Kulesza, Levy, Matveev, Open Problems in Topology II, Ch. 67)
Question 4, p. 728: for each n, X with dim X = dim X^n = 1 and dim X^(n+1) = 2. It is the case k = 1 of Theorem 1. Known from:
- https://github.com/DRMacIver/topology-by-example, file lean/TopologyByExample/OpenProblems/ContinuaAndDimension.lean (read by me at commit 1d5a42e, 28 Dec 2026): the statement DimOnePowerNDimOnePowerNPlusOneDimTwo, in a file of open problems that says it excludes resolved ones; the referee gives its catalogue number as TBE-OP-3598. Question 3 of the same chapter is Kulesza's Question 3.
- https://github.com/AItoBit/Open_Problems_in_Topology_II and https://github.com/luiscnoguera/Topology-Open-Problems: quoted from the referee, who reports that the first says Questions 3-4 "remain untreated" and the second lists chapter 67 as "UNEXAMINED".
A copy of the book on another site was not opened.
Queries repeated on 28 Dec after the review: GitHub issues of 1337isnot1337/solved-conjectures with "Kulesza" (3302, 3314, 3440: other questions) and with "Question 4 topology II dimension powers"; issues with "dim X^n" "dim X^{n+1}" separable metric Kulesza (0); DataCite "Kulesza dimension powers" (0).

## Review before publication (28 Dec)
An independent referee (another AI agent) rederived every step of PROOF.md and tested Proposition 5 and Lemma 6 with separate programs: verdict correct, no change in the proof. Changes made after the report:
- attribution: the cases 2 <= n <= k+1 follow from Section 1 of Kulesza's paper (Theorem 1.1, Fact 2). I checked it: with one product of k sets A(i,1) and n products of A(i,2) over a partition of {1,...,k+1}, Fact 2 gives k for r < n and k+1 for r >= n; the method cannot give n >= k+2, because k+1 different indices occur in k+1 of the products. New: n >= k+2.
- the 2007 question for k = 1 is now cited.
- PROOF.md section 0: for n = k+2 the planes are pairwise disjoint lines (an earlier sentence said that they intersect for all larger n); the description of the induction of Kulesza; the case n = 1 of problem 909.
- wording on the finite checks: in the controls the inclusion is strict for most random families, not for all.
- logs/check3.log added.
