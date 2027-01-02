# Pass 925 — Leviathan: exact degree-preserving two-switch family for all repeated arms

Pass924 used three smaller-order replacements with a small reserve at the two shared hubs. The repeated three-edge bank actually supports two further **degree-preserving** perfect switch choices at every cleaned arm, simultaneously even if every arm is selected. Their potentially conflicting dyadic witnesses have a bounded and exact topology. The result is a direct true-minimum comparison, not an assumption that the huge family of equal-price arms itself supplies a forbidden power.

## 1. Two more absent edges and switches

Use the cleaned residual list of Pass924 in the edge-slack-reduced true minimum (thus v_i,b_i both cubic and private p_i,c_i). The cross edges p_i-y and c_i-s are absent: each would complete a C4 along the corresponding three-edge old arm route. The parallel edges p_i-s and c_i-y are absent except possibly at one index. Indeed either one, if present, supplies an actual length-four s-y route s-p_i-v_i-b_i-y or s-v_i-b_i-c_i-y. Different indices have disjoint relevant interiors, and two such routes produce C8. Omit this at most one additional index.

Now for every selected arm i, remove v_i,b_i and replace the four exterior incidences by either of these two perfect matchings:
```
P: p_i--s, c_i--y
X: p_i--y, c_i--s.
```
All the indicated edges are absent in the original graph. The four terminal site names are distinct and p,c endpoints are different across arms, so there are no duplicate edges even in the mixed comparisons. Every terminal's original degree is **unchanged**, including both high hubs and any old defect at a retained site. The entire graph has at most the one original defect. This comparison works for *every* nonempty subset and every independent selection of P/X choices, including changing the entire bank. The order decreases by exactly two per operated arm, so true minimum forces a dyadic cycle in every such graph.

The P edges lift individually to p_i-v_i-s and c_i-b_i-y, length two. Both can be used simultaneously, because their open parts v_i,b_i are distinct. An X edge lifts individually to p_i-v_i-b_i-y or c_i-b_i-v_i-s, length three. Both X edges at one index cannot be lifted simultaneously by those two paths; the two interiors are shared. We do not silently replace them with disjoint proper paths.

## 2. The exact conflict topology

Fix a forced simple dyadic cycle of length T in any such mixed comparison. A conflicting index is an X index for which this cycle uses both switched edges. At most two conflicting indices occur, because each consumes one of the two cycle incidences at **both** real hubs s,y. Let a be the count of used P edges and b the count of used X edges outside conflicting indices. All those nonconflicting edges lift independently with total saving a+2b; every actual retained incidence on the cycle is unchanged. If there are no conflicts, a+2b must be positive and the old cycle has length T+a+2b.

If exactly two indices i,j conflict, the cycle uses both hub incidences at those two indices and no other edges at the hubs. Replace both X switches by their P switches in the comparison. Deleting the four used X edges from the cycle leaves two paths pairing the two p sites with the two c sites (if the p sites paired with each other the old smaller cycle would already be split at y, impossible; likewise for c and s). The two P switches reconnect the two paths into a single simple cycle, regardless of which of the two pairings occurs. Its length in the comparison is still exactly T. Both P switches now lift with private interiors. This yields one genuine old simple cycle of length T+a+2b+4. This works even if no original intact arm remains unused, and uses the same actual untouched path portions.

If exactly one index i conflicts, delete its two X edges. The remainder consists of two independent paths pairing the four sites. Write R for its pairing of endpoints.

* If R pairs p_i with c_i and s with y, replacing X by P again gives a single simple cycle of unchanged price T. It lifts to an old cycle of length T+a+2b+2.
* Otherwise R pairs p_i with s and c_i with y (it cannot pair them as the removed X edges because that would already be two cycles). Now the P switch splits the witness into two simple cycles, each using precisely one new P edge. Lifting the two P edges to their own old length-two paths gives two **vertex-disjoint old simple cycles**, after lifting all nonconflicting portions, of total length T+a+2b+2. They really are disjoint: the two remainder paths were disjoint, all other used replacement legs have jointly private interiors as established above, and even two P legs of another index use distinct old sites. There is no double-count of a hub. Each of the two old cycle lengths is non-dyadic and at least three.

In the latter single-conflict case, if there is an intact original arm whose interiors are disjoint from the already lifted portions, there is also a *single* old cycle: reconnect p_i-c_i by its local length-three path, and s-y by that untouched independent length-three arm. These pairings cross between the two disjoint remainder paths, so they join into a simple cycle. The reserved arm avoids the conflicting pair. Its old length is T+a+2b+4. This optional conclusion is not used without the stated actual disjointness.

Thus every P/X comparison gives one of a short list of exact physical consequences: one non-dyadic cycle at a controlled positive offset above a power; or two disjoint non-dyadic cycles whose lengths sum to a power plus a controlled positive offset. This is stronger than treating X conflicts as arbitrary unsatisfied quotient walks. In particular, the only configuration that can resist the single-cycle lift without an unused-arm reserve is one conflicting index with a split pairing.

## 3. Singleton witnesses expose exact sums on the physical complement

For a single selected i, no other changed portions exist. Let H_i=H−{v_i,b_i}. The P comparison forces either an actual p_i-s or c_i-y path of price T−1 (one switch edge used), or two disjoint complementary paths with total price T−2 (two edges used, pairings cross or connect p_i-c_i and s-y). The latter case gives a single simple old cycle at T+2 by the private P lift.

The X comparison forces either an actual p_i-y or c_i-s path of price T'−1, or two disjoint paths with total price T'−2, with either the single-cycle or split outcome of §2. In the split outcome the two actual path endpoints are p_i,s and c_i,y; adjoining the two-edge old routes gives disjoint old cycles of lengths d_1+2,d_2+2 summing to T'+2. The two independent exponents T,T' remain independent. Pass924 supplies the concurrent D,S,Y mixed comparisons and its exact one-leg and untouched-arm exclusions; these two degree-neutral comparisons strengthen them without consuming hub degree.

## 4. Remaining role of the physical obstruction

The repeated bank of Pass923 must satisfy a product family of exact smaller-order comparisons even when all its arms are changed; no spare hub degree hypothesis remains for these switches. The conflict topology is bounded by actual hub visits, not by the number of replaced arms. This isolates the split single-conflict as the only unconditionally unresolved lift type in the degree-neutral comparisons (single-cycle lifts at a positive offset are not themselves forbidden). To obtain a contradiction, one still needs alignment of the resulting near-dyadic prices, control of the split path-pair sums, or a physical adjustable reserve that reaches the relevant next power. No such alignment is assumed here. BC-WEAK, BC-STRONG and Erdős #64 remain open.

[Controls](check_pass925.js) and [receipt](check_pass925.txt) exhaust all switch states of small physical fixtures and independently verify cycle lifting and conflict accounting, including both one-conflict pairings and the two-conflict simultaneous flip. They are geometry controls rather than a check of any assumed global minimum.
