# Erdős problem 909: powers whose dimension stays k and then jumps to k+1

Problem 909 (is there an n-dimensional space whose square is n-dimensional?) was answered by Anderson and Keisler in 1967.
This folder answers a later question on the same subject, Question 2 of J. Kulesza, Fund. Math. 150 (1996), p. 53.

**Theorem.** For all k ≥ 1 and n ≥ 2 there is a separable metric space X with dim X^r = k for 1 ≤ r < n and dim X^r = k+1 for all r ≥ n.

New for n ≥ k+2; for n ≤ k+1 it follows from Section 1 of Kulesza's paper, and for k = 1, n = 3 he had a space with dimensions 1, 1, 2 for the first three powers.
The case k = 1 is also Question 4 of Ch. 67 in Open Problems in Topology II (2007).

* `PROOF.md`: complete proof, by hand, in ZFC.
* `code/check1.py`: finite check of the main proposition (cycles carried by coloured planes), with controls that must fail.
* `code/check2.py`: finite check of the counting that gives the upper bound, with controls.
* `code/check3.py`: finite check of the lemma that the intersection of the partitions is not covered by coloured planes, with a control.
* `sh run_all.sh [python]`: runs all three; standard library only; under a minute; non-zero exit on failure.

Kulesza's conjecture (which sequences dim X, dim X², … occur) and his Question 3 are not settled here.

## Use of AI

The proof, the code and the text were written by Claude Opus 5.6 in Claude Code at the request of Daniel Seijo.
No human mathematician has checked the proof.
