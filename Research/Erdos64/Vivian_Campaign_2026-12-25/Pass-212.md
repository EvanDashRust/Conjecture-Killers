# Pass 212 — order 146 cubic bipartite case closed by two independent arguments

December 26, 2026 UTC. The unrestricted Erdős–Gyárfás conjecture is **OPEN**. This pass improves the **conditional cubic bipartite** lower bound from 146 to 148, using the principal numerical inputs N≥40 (one-defect, arbitrary maximum degree) and M3≥36 (two-defect, subcubic). The principal [circumference-39 completion](https://github.com/EvanDashRust/Conjecture-Killers/commit/5434d46e3db712ca8c9059117ff40779d9c83687) and the subcubic order calculation have not been independently replayed in full by this campaign. Pass 211 excludes all singular kernels at order 146 under those inputs; we now exclude the remaining invertible case. The two new arguments below are written and independent after their common distance inequality. Neither is a claim about general nonbipartite cubic graphs.

## 1. The common distance inequality

Suppose A is the 73-by-73 binary biadjacency matrix of a cubic bipartite dyadic-free graph, and is invertible over F2. Let X=A^{-1}, with its entries considered as the integers zero and one when measuring distance. Each inverse row and column has odd weight at least 41: a unit syndrome yields a physical projected graph with at most one bivalent, and N≥40. Each difference between distinct inverse rows (or columns) has even weight at least 36 by the two-defect projection. These projections are simple by square exclusion, and every projected dyadic cycle lifts by factor two.

Write row weights r_i=41+e_i, column weights w_j, and W=Σr_i=Σw_j=41·73+δ. Thus e_i and δ are nonnegative even integers. For clarity use rows of X indexed by original column sites. For each original row k, the three inverse rows of its neighboring columns i,j,l xor to e_k. Their three pair distances are accordingly r_l+1−2X[l,k], r_j+1−2X[j,k] and r_i+1−2X[i,k]. Set s_k=X[i,k]+X[j,k]+X[l,k], which is one or three, and a=#k with s_k=1. There are precisely 3·73 unordered same-row pairs; no repeat by square exclusion. Summing the three distances over physical row neighborhoods gives 3W−3·73+4a.

Include the zero vector along with all inverse rows. The sum of their unordered distances is D=Σ w_j(74−w_j), at most 73·41·33−10δ=98,769−10δ (each excess integer is even). Let S be the total excess above 36 over unordered nonzero pairs not sharing an original row. Then
```
D = 4W + 36(C(73,2)−219)−219 +4a + S
  = 98,477 +4δ+4a+S.
```
Therefore **14δ+4a+S≤292**, in particular δ≤20, S≥0. The transpose gives the same inequality with roles reversed.

## 2. New parity-support proof of invertible exclusion

For each inverse row x_i form its sign row v_i=1−2x_i and V the sign matrix. Denote its Gram matrix by G=VV^T and J the all-ones matrix. Define the integral matrix
```
H=(G−J)/4.
```
All distances between distinct inverse rows are even, so entries are integral. The diagonal is 18, which vanishes modulo two. Off diagonal H_ij=18−d(x_i,x_j)/2. We estimate the support of H over F2.

For a same-row pair {i,j} with common physical row k and third neighbor l, its distance is r_l+1−2X[l,k]. Consequently H_ij modulo two equals 1+X[l,k]+t_l, where t_l=(r_l−41)/2 modulo two. Ignoring t_l, the row k with s_k=1 contributes exactly two nonzero unordered entries, and one with s_k=3 contributes none. Each nonzero t_l can change one entry for each of the three physical neighbors of l, so there are at most 2a+3δ/2 such same-row entries. For noncoincident physical row pairs of inverse rows, the distance is even and at least 36. A nonzero H_ij requires distance at least 38, so their nonzero unordered entries number at most S/2. Summing and applying the common inequality,
```
# unordered nonzero entries of H mod2
 ≤ 2a+3δ/2+S/2 ≤ 146−11δ/2.
```

On the other hand expand G over the integers:
```
H_ij=18−(r_i+r_j)/2+(XX^T)_ij.
```
Thus modulo two H=J+t1^T+1t^T+XX^T. Since A and A^T have row sums three, they preserve the all-one vector over F2, and AX=I. Multiplying by A and A^T gives the exact parity identity
```
A H A^T = J+ I + z1^T+1z^T   (over F2),    z=At.
```
Write q=wt(z)≤3wt(t)≤3δ/2. The right side is nonzero exactly at distinct coordinates of the same z bit. Its support size is 73·72−2q(73−q)≥5256−219δ. But a single ordered nonzero H entry can affect at most 3·3=9 entries in AHA^T, so the support on the left is at most 18(146−11δ/2)=2628−99δ. This would require 2628≤120δ, impossible for δ≤20. No lower-bound approximation on cancellation was used; cancellation only reduces that upper support bound.

The attached arithmetic and matrix replay constructs 80 invertible square-free cubic circulant bipartite incidences over eight dimensions, checking the exact same-row identities and full parity identity (9,600 pairs, 167,600 Gram entries). These controls are not presumed dyadic-free and do not stand in for the proof. All eleven even δ profiles through 20 give a strict contradiction. This excludes the last order-146 case.

## 3. Second, independent proof via improved sign-sum counting

An independent concurrent check found the following strengthening of Pass 205. We verified its local arithmetic and two double counts independently. Transpose the conventions: take columns of X as the 73 token vectors and r_i the row weights, w_i the column weights. For a physical column j with three neighboring inverse columns of weight 41, call them i,k,l. Their xor is e_j. Define T_j as the other coordinates where all three are zero. If s_j is their total on j, then |T_j|=72−(123−s_j)/2, equal to 12 for s_j=3 and 11 for s_j=1. Their three sign vectors plus the all-one vector sum to four on T_j, 4−2s_j on j, zero elsewhere.

For each of the other 70 token vectors q, let b_q be the number of i,k,l with which it shares a physical column. Every ordinary token-pair sign dot is at most 1; a shared-column pair has distance at least 40 and dot at most −7. The dot with the all-one vector is at most −9. Hence the dot with the displayed sign sum is at most −6−8b_q. If k_q is its count of ones on T_j and x_q its bit on coordinate j, this dot is exactly 4|T_j|−8k_q+(4−2s_j)(1−2x_q). It follows that k_q≥7+b_q for s_j=3, and k_q≥7+b_q−x_q for s_j=1. The sum of b_q over all 70 outsiders is exactly 12: each of the three tokens has two other physical columns, each with two other partners, all outside the triple and with no repeated pair by C4 exclusion.

Call j good when all its inverse neighbors have weight 41 and s_j=3. By the inequality in Section 1, at least 73−3δ/2−a≥2δ columns are good. For each good j, the rows on T_j have total weight at least 70·7+12=502, exceeding 12·41 by ten. A heavy coordinate p of row weight r_p≥43 belongs to at most nine T_j over **all** physical columns, including those not good: for j≠p the inverse triple selects either zero or two bits there, so that membership is 72−(3r_p−s_p)/2≤9. Double counting the excess gives 20δ≤9δ, so δ=0. Now no good columns can exist (again by their excess), hence all s_j=1. Take any j. In the s_j=1 case Σ outsider x_q=41−1=40, so Σ k_q≥70·7+12−40=462. The exact capacity is 11·41=451, contradiction. Arithmetic replay checks all 16 local cases and all 429 allowed integer (δ,a) profiles, leaving only (0,73) for the final impossible count. This is a separate proof of the same conditional exclusion.

**Consequence.** Passes 205–206 exclude all orders through 144 under the earlier numerical inputs. The stronger N≥40, M3≥36 plus Pass 211 excludes singular order 146; Sections 2 or 3 now exclude invertible order 146. Thus every cubic bipartite dyadic-free graph must have at least **148 vertices**, conditional on the reported principal bounds. This is not a solution of #64 and not a bound of 148 for arbitrary cubic graphs.

## 4. Updated typed fibre screens for near-bipartite cases

Re-run Pass 205's exact relaxed integer profile packing with N=40, M3=36. The unit-token threshold becomes 41, and co-column token pairs require even distance at least 40. The baseline and typed capacity programs also retain the private padded-bit and physical incidence overlap rules. All 132 literal row-pattern controls (284,026 assignments) agree. The relaxed profile lower limits before incorporating Sections 2–3 are:

| edges off max cut | two bivalents, Pass205 → now | cubic, Pass205 → now |
|---:|---:|---:|
| 0 | 144 →144 | 144 →144 (now 148 by structural proof) |
| 1 | 142 →142 | impossible |
| 2 | 136 →138 | 142 →142 |
| 3 | 118 →128 | 140 →140 |
| 4 | 108 →108 | 118 →128 |
| 5 | not tested | 116 →118 |

The displayed even orders are first surviving integer profiles, not constructions; smaller orders are excluded by the relaxation using the previously proved starting bound. For cubic graphs no max-cut size of one is possible by the parity/profile constraint. The principal's updated arbitrary-degree result for at most one removed edge is at least 120 vertices, independent of the subcubic refinements. The new typed calculations strengthen four entries apart from the cubic bipartite structural improvement.

## 5. A direct small projected-graph search, incomplete

To strengthen the numerical input further, initiate an exact chord-matching search in the one-defect subcubic class using the reported circumference≥40. At order 40 a counterexample is cubic and Hamiltonian; at order 41 a one-defect counterexample is either Hamiltonian with one missing matching vertex, or has a longest cycle of length 40 plus one outside vertex attached to two or three distinct rim sites. In the latter case the remaining rim vertices are matched by chords, with one missing rim vertex only when the outside vertex has degree three. Any outside-spoke base must itself avoid dyadic cycles before branching. These cases follow directly from degree parity, maximum degree three, and the circumference bound.

Implemented the 41-Hamiltonian branch, fixing the unmatched rim site to zero by rotation. Every other rim vertex receives one simple chord; chords are first screened for individual dyadic cycles. For two disjoint chords, the two disjoint-rim-arc pairings on their four cyclic endpoints give all two-chord cycles; conflict edges also include shared endpoints. An independent literal path traversal verifies all 154,290 disjoint candidate pairs for the 585 candidate chords at order 41, all 151,670 pairs at order 40, and three additional controls (303k+ pairs in primary cases, no discrepancies in 453,707 total checks). For a possible new chord, the search forbids any simple price-3,7,15,31 path between its ends in the prior graph. Price-3 can be omitted after pair-conflict screening, because a cycle with three or more matching chords needs at least six edges. Every added chosen chord is degree-preserving on the unmatched rim. Search pivots on the fewest live options, with alternative lookahead, path-based reasons and optional nogoods. A learned conflict is a subset of chosen chord decisions: every discarded candidate has a reason from an incident or conflicting chord or a witnessed physical cycle; a failed pivot resolves these reasons across each of its exhaustive choices. A timeout persists full chord prefixes for still-unsearched work, never declaring a timed-out subtree closed. The initial search used literal checks, then lookahead, and lastly the conflict-reason version; all three included in the archive, with the final checkpoint compatible with the last engine. Small-order checks agree between engines. No outside-vertex cases were completed, and no order-41 bound follows from this incomplete experiment.

Hamiltonian-41 prefix reached 164,573 visited nodes, 59,131 dead pivots, max 13 chosen chords, 46 unfinished prefixes; no complete matching. The checkpoint alone does not prove closure. The auxiliary order-28 b=26 also advanced to 139,392 calls, 89,512 leaves, 159 pending, 170,968 limited-mask cross-checks. Unrestricted M≥28 conditional / independent M≥24 unchanged.

Principal head at close remains [de0bd59](https://github.com/EvanDashRust/Conjecture-Killers/commit/de0bd593fcb501ba126aacb594585ec0f2ed3827); deep-mark/rigid-access geometry and successful-but-large attachments remain the central unrestricted obstruction. No Lean graph verification in this pass.
