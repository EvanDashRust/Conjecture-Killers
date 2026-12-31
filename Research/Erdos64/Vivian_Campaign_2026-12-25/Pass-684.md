# Pass 684 — Exact price phases before any cube selection

31 December 2026 UTC. Follow-up to [Pass 683](Pass-683.md) and the independent review of its modular filter. In [Restart 73](https://github.com/EvanDashRust/Conjecture-Killers/blob/b2eaad35e52e7d1ff009113f5cd671ff2c7e0c99/Research/Erdos64/work/astra63/ViseRestart73.md) the remaining high-circumference case has one common exact divisor e>=2. Its tests apply to individually valid states, even when two tests cannot be combined. So we can extract information from the entire matched bank and even its original incidence graph, before selecting an independent cube. No unconditional ceiling is claimed.

## 1. Premises and notation

Use the physical two-pairing switch region and exact alternative of [simultaneous_changes](https://github.com/EvanDashRust/Conjecture-Killers/blob/b2eaad35e52e7d1ff009113f5cd671ff2c7e0c99/Research/Erdos64/work/astra63/simultaneous_changes.md). All switch supports used in the states are private, each state consists of actual disjoint physical paths of the indicated pairing and joins unchanged exterior material in one circuit, the whole tested region is admissible, and each indicated price difference is within the cutoff V. These are hypotheses throughout. The price differences below are additive in individual signed physical changes. No claim that an arbitrary comparison can be used at the same time as another comparison.

The nested H family has zero principal matrix and common nonzero test row b. Other columns have diagonal delta_j in F_2 and test row c_j. Call a column ordinary when c_j is 0 or b. Define x_i and y_j as the signed integer changes at individual H switches and outside switches, respectively. Use e for the exact common divisor; never confuse it with a binary diagonal. In the witness bank, pair price a_i is the sum of its two constituent physical changes. For comparisons between sums or differences of two a_i it suffices that |a_i|<=V/2; other comparisons explicitly require their actual differences within V.

## 2. All but three matched prices are phase constrained

Before greedy cube selection, the mixed matrix T is lower triangular with T[j,i]=1 precisely for i<=j<=R_i. If i<j<=R_i, activate just pair i, or activate pairs i,j. The latter T on these two indices is [[1,0],[1,1]], whose solution Tu=1 is (1,0). By Pass 683's arbitrary-color formula the two connected states have identical response and identical named-port pairing. Their price difference is a_j. Thus **e divides a_j for every matched index covered by any earlier interval**.

The remaining start indices (not covered by any earlier mixed interval) have pairwise disjoint intervals. Pass 683's physical endpoint-color lemma gives at most two exceptional exterior colors among them. On all other such indices, the singleton matched pair response equals delta_i b^t b. On a diagonal-zero one it is zero, so e divides a_i. All diagonal-one singleton pair states have the same response, so their prices have one common residue modulo e. If there are two or more such indices, any two paired together (T=I) have zero response, giving twice that residue zero modulo e; two suffice, since the singleton comparisons also give equality of residues.

Consequently writing d=e/gcd(e,2), **all but at most three of the full matched bank's prices are multiples of d**. These three are the at most two exceptional colors at disjoint starts and a potential lone ordinary diagonal-one start. Every covered index or ordinary zero-diagonal start is actually divisible by e. When e is odd, all but three are divisible by e itself. When even, the only allowed nonzero residue on the nonexceptional starts is e/2.

This improves the earlier filter's dependence on the chosen independent subfamily to the whole bank. A positive pair bank strictly below d has at most three pairs. This requires a genuine small positive price supply; it does not follow from rank alone.

## 3. Phase propagation before witness matching

For any H row i incident with an outside column j, the two-switch principal matrix is [[0,1],[1,delta_j]], nonsingular. Its exact boundary response is

    delta_j b^t b + b^t c_j + c_j^t b.                   (1)

It depends on j but not on i. Thus whenever a single outside column is adjacent to H rows i,i', their individual prices x_i,x_i' are congruent modulo e if the price difference fits V. If the H prices lie in a common interval of width V, the phase is constant on each connected component of the overlap graph of the actual column ranges. No global connectedness is assumed: distinct H rows imply start/end witnesses but do not imply overlapping ranges.

For ordinary j, (1) is just delta_j b^t b. All incident zero-diagonal pair sums are zero modulo e. All incident diagonal-one pair sums have a common residue Z, provided the differences of these pair prices fit V. Thus for any two columns incident with the same H row and of the same ordinary diagonal, the individual column savings agree modulo e under that cutoff. Across a connected component one has two possible phases for ordinary columns: -X and Z-X, where X is the common H phase. These are congruences only, not equalities of physical lengths.

## 4. New single-switch exclusion and a three-switch supplement

The pair congruence is not the strongest comparison if the outside column has diagonal one. Its singleton state {j} is already connected and responds with c_j^t c_j. Thus:

* If c_j=0 and delta_j=1, compare {j} with the original reference. Their response is zero. The exact test forces e|y_j.
* If c_j=b and delta_j=1, compare {j} with {i,j} for every incident H row i. Both responses are b^t b. The exact test forces e|x_i.

In each case the tested difference is just the stated individual switch price, not the possibly much larger total cost of both switches. Therefore **when all individual prices tested are nonmultiples of e, no ordinary diagonal-one outside column can meet H**. In a triangular bank with all individual prices nonzero modulo e, this leaves every ordinary matched column diagonal zero. The statement does not forbid exceptional columns; it also does not mean these singleton choices can all be activated jointly.

A supplementary mixed-triple test yields a related exclusion on individual outside prices without assuming the H switch is a nonmultiple. Suppose two ordinary columns j,l have a common H row i and opposite diagonals. Let q be their mutual binary entry. The principal block [[0,1,1],[1,delta_j,q],[1,q,delta_l]] is nonsingular since delta_j+delta_l=1. Pivot first on {i,j}: the remaining singleton l has diagonal one and row c_l+c_j+(delta_j+q)b. Pivot instead on {i,l}: the remaining singleton j has diagonal one and row c_l+c_j+(delta_l+q)b. Since c_j,c_l are in {0,b} and b is nonzero, exactly one of those two rows vanishes. In that pivot order, the triple and the initial pair have identical named pairing. The exact test therefore forces divisibility by e of the **other outside switch's individual price**. The two pair states have different responses (one zero, one b^t b), so exactly one agrees with the triple. This rules out overlapping ordinary columns of opposite diagonals if both their individual prices are nonmultiples of e, even when the shared H price is divisible by e.

These local restrictions target the small exact-divisor branch rather than merely increasing the bank size. For example, if each individual price is positive and less than e, then a covered matched ordinary pair cannot have arbitrarily small sum: the zero-diagonal pair sum must be e (when both individual changes are positive and <e). The exact residue here is independent of the cycle reserve width.

## 5. Why parity needs a physical argument, not just more rank

There is an arbitrarily large *abstract* double-occurrence-word bank satisfying the above rules with unit prices and e=2. In two gaps arrange

    C1 H1 C1 C2 H2 C2 ... Ck Hk Ck | Hk ... H2 H1,

where the bar and the circular wrap are outside cuts. Take all switch diagonals zero. The H intervals are strictly nested with common nonzero test row b. Each C_i has both visits in the first gap, alternating only with H_i; the C intervals are pairwise disjoint. The complete ordinary matrix is [0 I; I 0]. It has rank 2k. An active set is nonsingular exactly when it consists of complete matched pairs; every such set has response zero. Assign unit price to each switch as formal bookkeeping: all connected states change price by an even number. Thus neither arbitrary rank, nor independent pairing choices, nor the exact-price filters alone force an odd adjustment. This is **not** a physical minimum-graph counterexample: the formal switches may fail to have the required full actual physical stars and alternative path prices in a dyadic-free graph. It identifies the parity gap that a graph-theoretic argument must bridge.

## 6. Controls and next step

[Self-authored finite check](check_pass_684.js), [receipt](check_pass_684.txt). On 120 actual nested-word fixtures with real external cuts and arbitrary column colors, checked full binary responses and separate half-edge named-port pairings for 1,252 earlier-cover tests, 299 uncovered zero tests, 245 equal-response diagonal-one tests and 245 double tests, 11,770 individual same-column phase comparisons, 2,385 single-column neighbor tests, 439 single-column direct tests, and 1,264 mixed triples. Verified all 4,096 states of the 12-pair parity model. These calculations only test the finite circuit identities and pairing geometry, not physical eligibility or Lean verification.

The next target is to find a genuinely realizable odd or otherwise nonneutral short change (including a single-switch comparison as in §4) in the hard branch, or use the proper two-power apex supply to generate a compatible reserve. The stronger all-but-three filter saves the entire rank of the matched bank; it cannot resolve an unavoidable even-phase circuit model. No claim of an absolute vertex or circumference ceiling.
