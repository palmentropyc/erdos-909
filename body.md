**Statement.** Problem 909 asks for a space S of dimension n such that S² also has dimension n. That question was answered by Anderson and Keisler in 1967 (all finite powers can have dimension n). This text does not concern the original question; it answers a later question in print about the same phenomenon.

**Known.** J. Kulesza (The dimension of X^n where X is a separable metric space, Fund. Math. 150 (1996), 43–54) constructed a separable metric X with dim X = dim X² = 1 and dim X³ = 2, conjectured that the sequences dim X, dim X², … are exactly the increasing subadditive ones, and asked (p. 53):

"Question 2. Given k and n ≫ k, is there X such that dim X^r = k if r < n, and dim X^n > k? More specifically, is there a space X_n, for each n > 3, such that dim X_n^r = 1 if r < n and dim X_n^n = 2? Our example in Section 2 is X_3."

I found no answer. The case k = 1 was asked again in 2007 (Kulesza, Levy, Matveev, Open Problems in Topology II, Ch. 67, Question 4, p. 728), and a public catalogue of open problems (github.com/DRMacIver/topology-by-example) still listed it as open on 28 December 2026. I could not open that chapter or the survey by Pol and Toruńczyk (2002); I know the first from public indexes.

**Result.** For all integers k ≥ 1 and n ≥ 2 there is a separable metric space X with dim X^r = k for 1 ≤ r < n and dim X^r = k+1 for all r ≥ n. So both parts of Question 2 have the answer yes. For 2 ≤ n ≤ k+1 this already follows from Section 1 of Kulesza's paper; the new cases are n ≥ k+2. The proof is in ZFC.

**Method.** Put D = k+1 and let n ≥ k+2 (smaller n follow by grouping factors). As in the earlier constructions, sets A_1,…,A_n in the plane are built by transfinite induction. Each step that concerns them adds one point (x_i, t) to every A_i, with the same new t. The point x must lie in a given intersection L of D partitions of an n-cube, which gives dim(A_1×…×A_n) ≥ D. It must also avoid a family of planes of codimension D, which makes every product that omits some A_i at most k-dimensional.

The new part is the proof that such an x exists.

1. The forbidden planes fix D coordinates. Each has a colour i in {1,…,n}, coordinate i is not among the fixed ones, and two planes with the same value of a common fixed coordinate have the same colour.
2. Proposition: if D ≥ 2, every (n−D)-cycle mod 2 (dual to Čech cohomology with compact supports) carried by a countable union of such planes is a sum of n cycles, the i-th one invariant in the direction e_i. The proof uses slices, the Baire theorem and one exceptional plane E; the cycle left after subtracting the invariant ones is shown to vanish, using the colour of E and a second fixed coordinate of E.
3. If L were contained in the union of the planes, it would carry a nonzero cycle of this kind. One of the D linear forms used for the partitions is x_1+…+x_n, which is not constant in any coordinate direction. This forces the invariant parts to vanish near the centre of the cube, where the cycle is not zero.
4. There may be uncountably many planes, but fewer than the continuum. A Polish set covered by fewer than continuum many coordinate planes is covered by countably many of them, so the continuum hypothesis is not needed.

A further product of k sets, built in the same induction, makes dim X^r ≥ k for every r.

**How to check.** PROOF.md is self-contained apart from standard facts of dimension theory and cohomology, which are listed there. `sh run_all.sh` runs three finite tests (standard library only, under a minute): the Proposition in cubical models for n = 3, 4, 5, with controls (no colour rule, or D = 1) in which it fails for most random families; the counting for the upper bound; and step 3 in a grid, with a control without colours. The proof does not depend on them.

**What is not ours.** The answer to Problem 909 (Anderson–Keisler), the question, the cases 2 ≤ n ≤ k+1, a space with dimensions 1, 1, 2 for the first three powers (Kulesza), and the scheme of the induction (Anderson–Keisler, Kulesza).

**Status.** Question 2 of Kulesza: answered (yes), with a proof by hand. Not settled: his conjecture and his Question 3. The space is not explicit (the construction well-orders the continuum). Written by an AI system (Claude Opus 5.6); no human mathematician has checked it.
