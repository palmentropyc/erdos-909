# Spaces whose powers keep dimension k up to the exponent n-1 and then jump to k+1

All spaces are separable and metrizable, `dim` is the covering dimension, `I = [0,1]`,
`[n] = {1,...,n}`, `c` is the cardinality of the continuum. No set-theoretic hypothesis beyond
ZFC is used.

## 0. Statement and what was known

Erdős problem 909 asks for a space S of dimension n such that S² also has dimension n (n ≥ 2; for
n = 1 Erdős's space of the rational points of Hilbert space has this property). It was answered by Anderson and Keisler (1967): for every n there is a separable metric space all of whose
finite powers have dimension n.

J. Kulesza, *The dimension of X^n where X is a separable metric space*, Fund. Math. 150 (1996),
43–54, constructed X with dim X = dim X² = 1 and dim X³ = 2, conjectured that the sequences
(dim Xⁿ) are exactly the increasing subadditive ones, and asked on p. 53:

> QUESTION 2. Given k and n ≫ k, is there X such that dim X^r = k if r < n, and dim X^n > k? More
> specifically, is there a space X_n, for each n > 3, such that dim X_n^r = 1 if r < n and
> dim X_n^n = 2? Our example in Section 2 is X_3.

**Theorem 1.** For all integers k ≥ 1 and n ≥ 2 there is a separable metric space X with

    dim X^r = k  for 1 ≤ r < n,      dim X^r = k+1  for all r ≥ n.

So the answer to both parts of Question 2 is yes, for every n ≥ k+2; for smaller n this was known (see
the next paragraph). (For k = 0 there is no such space, because the powers of a 0-dimensional space are 0-dimensional.)

**What is new and what is not.** The cases 2 ≤ n ≤ k+1 follow from Section 1 of Kulesza's paper. His Theorem 1.1 gives
subsets A(i,j) of the plane, and his Fact 2 computes the dimension of the powers of a free union of products of
different A(i,j): it is the largest number of different first indices i, for one j, that occur in r of the products. Take the free union
of ∏_{i≤k} A(i,1) and of the n products ∏_{i∈I_g} A(i,2), where I_1,…,I_n is a partition of {1,…,k+1} into nonempty sets: the
result is k for r < n and k+1 for r ≥ n. This method stops at n = k+1, because k+1 different indices already occur in k+1 of the products. For k = 1, n = 3 he constructed, in
Section 2, X with dim X = dim X² = 1 and dim X³ = 2. New here are the cases n ≥ k+2; for (k,n) = (1,3) only the value of all higher powers is new.

The case k = 1 was asked again by Kulesza, Levy and Matveev (Open Problems in Topology II, 2007, Ch. 67, Question 4, p. 728; cited
from public indexes of the book, not opened): for each n, is there X with dim X = dim X^n = 1 and dim X^{n+1} = 2? The public catalogue
https://github.com/DRMacIver/topology-by-example lists it among the open problems on 28 December 2026
(file lean/TopologyByExample/OpenProblems/ContinuaAndDimension.lean, commit 1d5a42e). Theorem 1 with k = 1 answers it: yes, for every n.

The conjecture (Kulesza's Question 1) and his Question 3 are not settled here.

The general plan (a transfinite induction that adds points with a common second coordinate, in order
to meet every set of a family of size c, which gives the lower bound, while avoiding small sets, which gives the upper bound) is that of Anderson–Keisler
and Kulesza. For n = k+2 the planes are pairwise disjoint lines in Rⁿ; for n > k+2 they have dimension n−k−1 ≥ 2 and may intersect. The new part is Proposition 5 and Lemma 6, which show
that such a family of planes cannot contain the intersection of the partitions.

Throughout, **D = k+1 ≥ 2**.

## 1. Cycles

For a locally compact space F let H^e_c(F) be cohomology with compact supports and coefficients F_2,
and H_e(F) = Hom(H^e_c(F), F_2). This is Borel–Moore homology with coefficients F_2. Standard facts (textbooks: G. E. Bredon, Sheaf Theory, 2nd ed., Springer 1997, chapters II and V; B. Iversen, Cohomology of Sheaves, Springer 1986, chapters III and IX; I did not check the numbering of the single statements there):

* (H1) If A ⊂ F is closed there is a natural exact sequence
  … → H_e(A) → H_e(F) → H_e(F∖A) —∂→ H_{e-1}(A) → …. Restriction to open sets and push-forward under
  proper maps are natural and commute with ∂. If A ⊂ A' ⊂ F are closed, then
  H_e(F∖A) → H_{e-1}(A) → H_{e-1}(A') equals H_e(F∖A) → H_e(F∖A') → H_{e-1}(A').
* (H2) H_e(F) = 0 for e > dim F. Hence, if dim F ≤ e, H_e(A) → H_e(F) is injective for closed A; we
  then regard H_e(A) as a subset of H_e(F) and say that its elements are *carried by* A.
* (H3) If dim F ≤ e and z ∈ H_e(F) restricts to 0 on each set of an open cover, then z = 0
  (Mayer–Vietoris and H^{e+1}_c = 0). So z has a support |z|, the complement of the largest open set
  on which z is 0; z is carried by |z|.
* (H4) If M is a connected e-manifold, H_e(M) = {0,[M]}, [M] restricts to a nonzero class on every nonempty open set, and
  H_e(A) = 0 for closed A ≠ M.
* (H5) If J is an open interval and τ ∈ J, the map H_e(G×J) → H_e(G×(J∩(τ,∞))) —∂→ H_{e-1}(G×{τ}) is
  an isomorphism.

A *plane* is a set P = {x ∈ R^m : x_q = c_q (q ∈ Q)}, Q = Q_P ⊂ [m]; its dimension is m−|Q|. A box is
a product of m open intervals.

**(B)** *Let F be locally closed in R^m and contained in the union of countably many planes of dimension ≤ e, and let
0 ≠ z ∈ H_e(F). Then there are a box M and one of the planes, P, with dim P = e,
F∩M closed in M, |z|∩M = P∩M and z|M = [P∩M] ≠ 0.* Indeed dim F ≤ e by the countable sum theorem, |z| is a nonempty locally
compact space covered by countably many relatively closed sets |z|∩P; by Baire one of them contains |z|∩M ≠ ∅ for
some box M. Then z|M ≠ 0 is carried by P∩M, a connected manifold, and (H4) applies. The box M can be taken
inside any given open set that meets |z|, and as small as we like.

**Slices.** Let F be closed in a box B = B'×J, where J is the interval of the coordinate i. For τ ∈ J put
F_τ = F ∩ {x_i = τ} and let σ^i_τ : H_e(F) → H_{e-1}(F_τ) be restriction to {x_i > τ} followed by ∂.
Using {x_i < τ} gives the same map, because the composition H_e(F) → H_e(F∖F_τ) → H_{e-1}(F_τ) is 0. Slices commute with restriction to
sub-boxes, and σ^iσ^m = σ^mσ^i for i ≠ m (the two compositions of connecting homomorphisms of a 3×3 diagram agree up to sign; coefficients are F_2).

**Projections.** Let F ⊂ B'×J be closed, s < s' in J, π : B → B' the projection, G = π(F∩{s ≤ x_i ≤ s'}),
G_0 = π(F_s) ∪ π(F_{s'}). These are closed in B', since π is proper on F∩{s ≤ x_i ≤ s'}. For z ∈ H_e(F) let
V = V_{s,s'}(z) ∈ H_e(G∖G_0) be the image of z|{s < x_i < s'} (restrict to the complement of π^{-1}(G_0), then push forward). By naturality

    (1)   ∂V = π_*σ_s(z) + π_*σ_{s'}(z)   in H_{e-1}(G_0).

## 2. Coloured families of planes

Fix n ≥ D+1 and d = n−D ≥ 1. A *coloured family* is a **countable** set 𝒫 of planes {x_Q = c} in Rⁿ with |Q| = D
(so of dimension d), with a map col: 𝒫 → [n], such that

* (C1) col(P) ∉ Q_P;
* (C2) if q ∈ Q_P∩Q_{P'} and P, P' have the same constant c_q, then col(P) = col(P').

Let C_i be the countable set of the constants c_i(P), P ∈ 𝒫, i ∈ Q_P. A number τ is *generic* for the coordinate i if τ ∉ C_i.

For a box B let Z(B) be the group of the classes z ∈ H_d(F), F closed in B and F ⊂ ∪𝒫; F and F' are compared in H_d(F∪F'), which is
legitimate by (H2) because dim(F∪F') ≤ d. Let Z_i(B) be the subgroup of the classes carried by a closed set of the form
G×J_i ⊂ ∪𝒫, G ⊂ ∏_{m≠i} J_m (J_i the i-th side of B). Let I(B) = Z_1(B)+…+Z_n(B).

For generic τ ∈ J_i, F_τ is covered by the sets P∩{x_i = τ} with i ∉ Q_P, so π(F_τ)×J_i ⊂ ∪𝒫. By (H5) there is exactly one
class P_i z = P_i^τ z ∈ H_d(π(F_τ)×J_i) whose slice at τ is σ^i_τ(z). It lies in Z_i(B).

**Lemma 2.** *(a) P_i z = z for z ∈ Z_i(B). (b) P_m Z_i(B) ⊂ Z_i(B). (c) P_iP_m = P_mP_i. (d) P_i commutes with restriction to a sub-box
whose i-th side contains τ.*

Proof. (a) z and P_i z are both carried by G×J_i and have the same slice at τ; use (H5). (b) If z is carried by G×J_i, then P_m z
(m ≠ i) is carried by the product of {y : (y,τ_m) ∈ G}, J_m and J_i. (c) For i ≠ m both classes are carried by the set of x ∈ B such that replacing x_i, x_m by τ_i, τ_m gives a
point of F. That is a product with J_i×J_m, so by (H5) a class on it is determined by its double slice σ^mσ^i, and by
commutation of slices both have double slice σ^mσ^i z. (d) is naturality. ∎

For τ ∈ B with all τ_i generic put Λ_τ = ∏_i (1−P_i^{τ_i}).

**Lemma 3.** *For z ∈ Z(B): z ∈ I(B) if and only if Λ_τ z = 0. Moreover z−Λ_τ z ∈ I(B) and P_iΛ_τ z = 0 for all i.*

Proof. Expanding the product, z−Λ_τz is a sum of terms P_{i_1}…P_{i_s}z with s ≥ 1, which lie in I(B). If z ∈ Z_i(B), then
Λ_τ z = ∏_{m≠i}(1−P_m)(1−P_i)z = 0. The last claim follows from (c) and P_i² = P_i. ∎

Call a box N ⊂ B *good* for z ∈ Z(B) if z|N ∈ I(N). Sub-boxes of good boxes are good.

**Lemma 4.** *If every point of a box N has a good box neighbourhood, then N is good.*

Proof. Let N'×J and N'×J' be good, where J, J' are overlapping intervals of one coordinate. Take τ ∈ N'×(J∩J') generic. By Lemma 3 and
Lemma 2(d), Λ_τ(z|N'×(J∪J')) vanishes on N'×J and on N'×J', hence it is 0 by (H3), and N'×(J∪J') is good. If N_0 is a box with compact
closure in N, a Lebesgue number gives a finite grid of good boxes, products of consecutively overlapping intervals; joining them one coordinate
at a time, N_0 is good. Finally N is an increasing union of such N_0 containing a fixed generic τ; Λ_τ(z|N) vanishes on each, so it is 0. ∎

**Proposition 5.** *Let D ≥ 2 and let 𝒫 be a coloured family. Then Z(B) = I(B) for every box B: every d-cycle carried by ∪𝒫 is a sum of
n cycles, the i-th one invariant in the direction e_i.*

Proof. Let z ∈ Z(B) and let T be the closed set of the points of B without a good box neighbourhood. By Lemma 4 it is enough to show T = ∅. Suppose T ≠ ∅. Points
off |z| have good neighbourhoods, so T ⊂ |z| ⊂ ∪𝒫, and by Baire there are a box B_1 ⊂ B and E ∈ 𝒫 with ∅ ≠ T∩B_1 ⊂ E. Translating, E = {x_q = 0 for q ∈ Q}, |Q| = D. Let
**j = col(E)**, so j ∉ Q. Choose τ ∈ B_1 generic with τ_q < 0 for q ∈ Q, and put w = Λ_τ(z|B_1). Then P_i^{τ_i}w = 0, that is σ^i_{τ_i}(w) = 0, for all i. By Lemma 4 every box
N ⊂ B_1 disjoint from E is good for z, and also for w because w−z|B_1 ∈ I(B_1).

*Step 1: w = 0 on {x_q < 0}, for every q ∈ Q.* This part N of B_1 is a good box that contains τ. So 0 = Λ_τ(w|N) = w|N, because all P_i^{τ_i}w are 0.

*Step 2: on R_q = B_1∩{x_q > 0}, q ∈ Q, w|R_q ∈ Z_q(R_q).* Let τ' be τ with τ_q replaced by a generic number τ'_q > 0. R_q is good, so Λ_{τ'}(w|R_q) = 0. For
i ≠ q, P_i^{τ_i}(w|R_q) = (P_i^{τ_i}w)|R_q = 0. Hence (1−P_q^{τ'_q})(w|R_q) = 0.

*Step 3: let q ∈ Q, N = R_q, F = |w|∩N, and let π be the projection of N along e_j onto N'. Then V_{s,s'}(w|N) = 0 for all generic s < s' in J_j.*
Since D ≥ 2 there is **q' ∈ Q, q' ≠ q**. To simplify notation let q' = 2. Let G, G_0, V be as in (1), e = d.

(3a) By Step 1, F ⊂ {x_2 ≥ 0}, so G ⊂ {x_2 ≥ 0}. We claim dim(G∩{x_2=0}) ≤ d−1. This set is covered by the sets π(P∩{x_2 = 0}), P ∈ 𝒫. If 2 ∉ Q_P,
then dim(P∩{x_2=0}) = d−1. If 2 ∈ Q_P and P meets {x_2=0}, then c_2(P) = 0 = c_2(E), so col(P) = j by (C2), j ∉ Q_P by (C1), P is parallel to e_j and dim π(P) = d−1.

(3b) G_0∩{x_2=0} is covered by projections of the sets P∩{x_j=s, x_2=0} and P∩{x_j=s', x_2=0}. As s, s' are generic, only P with j ∉ Q_P occur. In the coordinates other than j and 2 the
projections are: for 2 ∉ Q_P, planes of dimension d−2; for 2 ∈ Q_P, the planes {x_{Q_P∖2} = c_{Q_P∖2}(P)} of dimension (n−2)−(D−1) = d−1, and there col(P) = j as in (3a).

(3c) By Step 2 for q' = 2, w restricted to N∩{x_2 > 0} is carried by a set K×(0,b), where (0,b) is the part of J_2; its support is again of this form [(H5) and naturality],
so G∩{x_2>0} = G_2×(0,b) and G_0∩{x_2>0} = G_{02}×(0,b). Let V_2 ∈ H_{d-1}(G_2∖G_{02}) be the slice of V|{x_2>0}. Each {g}×(0,b), g ∈ G_2, lies in countably many sets π(P), so one of
them contains uncountably many of its points; for this P, 2 ∉ Q_P and g lies in the projection of P. So G_2 is covered by the projections of P ∈ 𝒫, 2 ∉ Q_P, to the coordinates other than 2 and j; they are
the planes {x_{Q_P∖j} = c_{Q_P∖j}(P)}, of dimension d−1 if j ∈ Q_P, and planes of dimension d−2 if j ∉ Q_P.

(3d) *V_2 = 0.* If not, by (B) there are a box M in the coordinates other than 2 and j, disjoint from G_{02}, and P ∈ 𝒫 with 2 ∉ Q_P, **j ∈ Q_P**, such that V_2|M = [R∩M] ≠ 0,
R = {x_{Q_P∖j} = c_{Q_P∖j}(P)}. Work in M×J_2 and write Ĝ = G∩(M×J_2), Ĝ^0 = Ĝ∩{x_2=0}, Ĝ_0 = G_0∩(M×J_2); then Ĝ_0 ⊂ Ĝ^0, and dim Ĝ^0 ≤ d−1 by (3a). By (H5), V = [(R∩M)×(0,b)] on Ĝ∖Ĝ^0, and
(R∩M)×[0,b) ⊂ Ĝ. So the boundary of V|(Ĝ∖Ĝ^0) in H_{d-1}(Ĝ^0) is [(R∩M)×{0}]. By (H1) it is the image of ∂V ∈ H_{d-1}(Ĝ_0). Hence (R∩M)×{0} ⊂ Ĝ_0. By (3b) and Baire a nonempty open part
of R∩M lies in one of the planes listed there; its dimension must be d−1, so R = {x_{Q_{P'}∖2} = c(P')} with 2 ∈ Q_{P'} and col(P') = j. Therefore Q_P∖{j} = Q_{P'}∖{2}, with the same constants. This set has D−1 ≥ 1
elements, so col(P) = col(P') = j by (C2). But j ∈ Q_P, which contradicts (C1).

(3e) By (3d) and (H5) V vanishes on {x_2 > 0}. So V is carried by (G∖G_0)∩{x_2=0}, which has dimension ≤ d−1 by (3a), and V = 0.

*Step 4: w = 0 on R_q for every q ∈ Q.* If not, by (B) there are a box M = M'×(u,u') ⊂ R_q, (u,u') in the direction e_j, and P ∈ 𝒫 with |w|∩M = P∩M ≠ ∅ and w|M = [P∩M].
If j ∈ Q_P, choose generic s, s' with u < s < c_j(P) < s' < u'. Over M' we have G = π(P), G_0 = ∅ and V_{s,s'}(w)|M' = [π(P)∩M'] ≠ 0, against Step 3. If j ∉ Q_P, choose s ∈ (u,u') generic, s ≠ τ_j.
By Step 3 and (1), π_*σ^j_s(w) = π_*σ^j_{τ_j}(w) in H_{d-1}(G_0), dim G_0 ≤ d−1, and the right side is 0. But σ^j_s(w) restricted to M is [P∩M∩{x_j=s}] ≠ 0, a contradiction.

*Step 5.* By Steps 1 and 4, w is 0 outside E, so w = 0 or w = [E∩B_1]. As j ∉ Q, w ∈ Z_j(B_1), so w = P_j^{τ_j}w = 0. Hence z|B_1 ∈ I(B_1), and the points of T∩B_1 have a good neighbourhood. This is a contradiction. ∎

Both hypotheses are needed. For D = 1 let z be the boundary of the octant {x_1>0,…,x_n>0}, carried by the planes {x_m=0} (with colours ≠ m); for D ≥ 2, without the rule (C1)–(C2), let z be the boundary of {x_D>0,…,x_n>0} in the subspace x_1=…=x_{D-1}=0. If all τ_i < 0 in the box, every P_i z is 0, so Λ_τ z = z ≠ 0 and z ∉ I(B) by Lemma 3, which does not use the colours.

## 3. Intersections of partitions are not covered by a coloured family

Let B = (−1,1)ⁿ, m_1(x) = x_1+…+x_n and m_j(x) = x_j for 2 ≤ j ≤ D. For δ > 0 let F_j^± = {x ∈ B̄ : ±m_j(x) ≥ δ}. A partition between closed disjoint sets F^−, F^+ of a space Y is a closed S ⊂ Y with
Y∖S = U^−∪U^+, where U^± are open, disjoint and F^± ⊂ U^±.

**Lemma 6.** *Let n ≥ D+1, D ≥ 2, δ = 1/(16n²). Let S_j be a partition in B̄ between F_j^− and F_j^+ (1 ≤ j ≤ D) and L = S_1∩…∩S_D. Then L∩B is not contained in ∪𝒫 for any coloured family 𝒫.*

Proof. Suppose L∩B ⊂ ∪𝒫. Define y_0 = [B] ∈ H_n(B) and y_j ∈ H_{n-j}(B∩S_1∩…∩S_j) as the boundary of the restriction of y_{j-1} to U_j^+, taken in the closed subset B∩S_1∩…∩S_{j-1}∩(S_j∪U_j^+).
Let z = y_D ∈ H_d(L∩B), so z ∈ Z(B).

*z ≠ 0 on N = (−1/(8n), 1/(8n))ⁿ.* The functions m_1,…,m_D, x_{D+1},…,x_n are linear coordinates of Rⁿ. For small η > 0 the set N_1 = {|m_j| < 2δ (j ≤ D), |x_i| < η (i > D)} is contained in N, since there |x_j| < 2δ for 2 ≤ j ≤ D
and |x_1| < 2Dδ+nη, 2Dδ < 1/(8n). Put A_j = {|m_j| ≤ δ}∩N_1. On N_1, S_j ⊂ A_j and U_j^+ ⊃ {m_j > δ}. By (H1), the image of y_j in H_{n-j}(A_1∩…∩A_j) is the boundary of the restriction to {m_j > δ} of the image of y_{j-1} in
H_{n-j+1}(A_1∩…∩A_{j-1}). By induction the image of z in H_d(A_1∩…∩A_D) does not depend on the partitions. For the partitions {m_j = 0} it is the class of W∩N_1, W = {m_1=…=m_D=0}, whose image under the
proper projection A_1∩…∩A_D → (−η,η)^d is the generator. So z|N_1 ≠ 0.

*z = 0 on N.* Choose τ ∈ (1/4,3/4)ⁿ with generic coordinates. By Proposition 5 and Lemma 3, Λ_τ z = 0, so z is the sum of the classes P_{i_1}…P_{i_s}z over the nonempty sets A = {i_1,…,i_s} ⊂ [n]. Such a class is carried by the set of the x ∈ B such that the point x^A, obtained from
x by replacing x_i by τ_i for i ∈ A, lies in L. If x ∈ N, then m_1(x^A) ≥ 1/4 − n/(8n) = 1/8 > δ, so x^A ∈ F_1^+ is not in L. Hence each of these classes is 0 on N. This contradicts the first part. ∎

**Lemma 7.** *Let Y ⊂ R^m be a Polish space covered by a family 𝓕 of fewer than c planes (of any dimensions). Then countably many members of 𝓕 cover Y.*

Proof. We show it for Y contained in a plane H = {x_R = c_R}, by induction on m−|R|. If some P ∈ 𝓕 contains H, or Y = ∅, we are done; this covers |R| = m. Otherwise every P ∈ 𝓕 that meets H has some q ∈ Q_P∖R, so P∩H lies in a set {x_q = const},
q ∉ R. Let Y^0 = Y, let Y^{ξ+1} be Y^ξ minus the union of its relatively open subsets on which some x_q, q ∉ R, is constant, and take intersections at limits. This decreasing family of closed sets is constant from a countable ordinal on; let Y^∞ be its last
value. If Y^∞ ≠ ∅, then for q ∉ R the closed set {(x,y) : x_q = y_q} has empty interior in Y^∞×Y^∞. So finitely many nonempty open subsets of Y^∞ can be shrunk to nonempty open subsets whose closures have pairwise disjoint images under every x_q, q ∉ R; the usual scheme gives a Cantor set
C ⊂ Y^∞ on which every x_q, q ∉ R, is injective. Each P ∈ 𝓕 contains at most one point of C, so 𝓕 does not cover C, a contradiction. So Y^∞ = ∅, and Y is a countable union of sets, each open in a closed subset of Y (hence Polish) and contained in some H∩{x_q = const}, q ∉ R.
Apply the induction hypothesis to each. ∎

**Corollary 8.** *Lemma 6 holds for every family 𝒫 of planes {x_Q = c}, |Q| = D, with a map col satisfying (C1), (C2) and |𝒫| < c, countable or not.* Indeed L∩B is Polish, so if ∪𝒫 contained it, a countable subfamily would, and (C1), (C2) pass to subfamilies.

## 4. Construction for n ≥ k+2

Let n ≥ D+1 = k+2. We construct sets A_1,…,A_{n+k} ⊂ R×I by induction on α < c. At stage α a number t_α ∈ I is chosen, and

* (first kind) one point (x_m, t_α) is added to A_m for each m ∈ [n], or
* (second kind) one point (x_m, t_α) is added to A_m for each m ∈ {n+1,…,n+k}.

There are c stages of each kind. The stages of the first kind enumerate all D-tuples (Ŝ_1,…,Ŝ_D) of partitions in I×B̄ between I×F_j^− and I×F_j^+; those of the second kind enumerate all k-tuples of partitions in I×[−1,1]^k between the opposite faces {x_j=−1}, {x_j=1}.

*Choice of t_α.* For a finite set T of reals let s(T) be its sum. T_0, T_0' denote finite subsets of {t_β : β<α}. We require t_α ∉ ℚ, t_α ≠ t_β for β < α, and

* (T1) x + i t_β + s(T_0∖{t_β}) + t_α ∉ ℚ for all i ∈ [n], T_0, t_β ∈ T_0 and all points (x,t_β) already chosen;
* (T2) (i−i')t_α + s(T_0) − s(T_0') ∉ ℚ for all i ≠ i' in [n], T_0, T_0'.

Each condition excludes countably many values, and there are fewer than c conditions.

*Choice of the points.* Second kind: the slices of the partitions at t_α are partitions of [−1,1]^k between opposite faces, so they have a common point (x_{n+1},…,x_{n+k}). First kind: let 𝒫_α be the set of all planes {x_Q = c} in Rⁿ for which there are i ∈ [n] and T_0 with

    Q ⊂ [n]∖{i},  |Q| = D,  c_q ∈ ℚ − i t_α − s(T_0)  for all q ∈ Q   (ℚ is the set of rational numbers),

with colour i. By (T2) the sets of numbers belonging to different colours are disjoint, so the colour is well defined and (C2) holds; (C1) holds by definition. Also |𝒫_α| < c. The slices of Ŝ_j at t_α are partitions between F_j^− and F_j^+ in B̄. By Corollary 8 there is
x = (x_1,…,x_n) ∈ B in the intersection of these slices and outside ∪𝒫_α. This means:

    (*)  for each i ∈ [n] and T_0, at most D−1 = k of the numbers x_m + i t_α + s(T_0), m ∈ [n]∖{i}, are rational.

**Lemma 9.** *Let m_1,…,m_r ∈ [n+k] and Π = A_{m_1}×…×A_{m_r}. Then dim Π ≤ k+1. If some i ∈ [n] is different from all m_j, then dim Π ≤ k.*

Proof. Let i be this index in the second case and i = 1 in the first. For an equivalence relation ~ on [r] let Π_~ be the set of the points ((x_j,t_j))_j of Π with t_j = t_l ⟺ j ~ l. It is the intersection of a closed and an open set, so an F_σ, and Π is the union of the finitely many Π_~. By the sum theorem it is enough to
bound dim Π_~. Let t_β̂ be the common value of t on a class β̂. The map

    ((x_j,t_j))_j ↦ ( (y_j)_j , (t_β̂)_β̂ ),   y_j = x_j + i t_j + (sum of t_γ̂ over the classes γ̂ not containing j)

is an embedding of Π_~ in a Euclidean space. If j ~ l and m_j = m_l, the two points coincide (A_m has at most one point with a given t), so y_j = y_l; keep one coordinate y for each pair (class, index m). Fix a point of Π_~, and let α be the largest stage among those of its t's, T_0 the set of the other t's. By (T1) the y of
the classes with t ≠ t_α are irrational; the t's are irrational. The remaining y are x_m + i t_α + s(T_0) for different m. If α is of the second kind, there are at most k of them. If α is of the first kind, by (*) at most k of those with m ≠ i are rational; the index m = i does not occur in the second case and gives at most one more in the first.
So the image lies in the set of the points of some R^N with at most k (respectively k+1) rational coordinates. This set has dimension ≤ k (respectively k+1): the points with exactly h rational coordinates form a countable union of relatively closed 0-dimensional sets, so a 0-dimensional set, and a union of h+1 sets of dimension 0
has dimension ≤ h. ∎

**Lemma 10.** *dim(A_1×…×A_n) ≥ k+1 and dim(A_{n+1}×…×A_{n+k}) ≥ k.*

Proof. Let A* = {(t,x) ∈ I×B̄ : (x_m,t) ∈ A_m for m ∈ [n]}. It is homeomorphic to a closed subset of A_1×…×A_n. Suppose dim A* ≤ k = D−1. By the theorem on partitions there are partitions S'_j in A* between A*∩{m_j ≤ −δ/2} and A*∩{m_j ≥ δ/2}, j ≤ D, with empty intersection. By the extension lemma for partitions there are partitions Ŝ_j in I×B̄
between I×F_j^− and I×F_j^+ with Ŝ_j∩A* ⊂ S'_j. The tuple (Ŝ_1,…,Ŝ_D) was treated at a stage α of the first kind, and the point (t_α,x) chosen there is in A* and in all Ŝ_j, a contradiction. The second claim is proved in the same way, with the faces {x_j ≤ −1/2}, {x_j ≥ 1/2} for S'_j. ∎

## 5. Proof of Theorem 1

*Case n ≥ k+2.* Let 𝔅 = A_{n+1}×…×A_{n+k} and let X be the disjoint union of A_1,…,A_n and 𝔅. X^r is a finite disjoint union of open and closed products of r factors taken from A_1,…,A_n,𝔅. If r < n, some i ∈ [n] is not used, so dim X^r ≤ k by Lemma 9, and dim X^r ≥ dim 𝔅 ≥ k. If r ≥ n, then dim X^r ≤ k+1 by Lemma 9
and X^r contains a copy of A_1×…×A_n, so dim X^r ≥ k+1.

*Case 2 ≤ n < k+2.* (This case also follows from Kulesza's Section 1, see section 0.) Take the sets A_1,…,A_{N+k} constructed for N = k+2, divide [N] into n nonempty groups, let A'_g be the product of the A_m with m in the g-th group, and let X be the disjoint union of A'_1,…,A'_n and 𝔅 = A_{N+1}×…×A_{N+k}. A product of r < n factors omits a whole group, so Lemma 9 gives dim X^r ≤ k; the other bounds are as before. ∎

## 6. What is computational, and limits

Nothing in the proof depends on a computation. `code/check1.py` compares, in finite cubical models, the space of all cycles carried by a coloured family with the span of the invariant ones (Proposition 5); in the controls (no colour rule, D = 1) the inclusion is strict for most of the random families. `code/check2.py` tests the count of Lemma 9 with formal parameters. `code/check3.py` tests Lemma 6 in a grid: in none of the 600 random coloured families does a cycle cross the tube around W, while with all coordinate planes such a cycle exists.

The space X is not given explicitly and has no reason to be Borel: the construction uses a well-ordering of the continuum. Standard facts are used without proof: (H1)–(H5), the sum and decomposition theorems, the characterisation of dimension by partitions, the extension of partitions from subspaces, and the fact that partitions between the opposite faces of a cube have a common point.
