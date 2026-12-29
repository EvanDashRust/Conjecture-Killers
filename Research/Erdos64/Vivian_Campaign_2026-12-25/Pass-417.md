# Pass 417 — small-circumference armed leaf blocks excluded; enlarging the pigeonhole patches

29 December 2026 UTC. This attacks the precise exceptional finite side in [Mabel's bounded all-pairs patch theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/431c4edf0f9dc1fc10ef8372031bdcc284381cd1/Research/Erdos64/work/astra63/weak_all_pairs.md#where-enlargement-can-fail). The proof is an exact finite topology and symbolic price certificate. The literal bound on logical circumference proved here is **seven** in general, or nine on the branch with no logical octagon. A logical octagon with active slots is not ruled out a priori.

## 1. Statement

Let B be a finite simple 2-connected logical graph containing a subdivision of K4. Each edge is bare of price one or admits an actual full interval \([l,2l+1]\), l≥1. Every bivalent site except possibly a single site x has one bare or active arm. Test all simple circuits inside B and, separately, all simple paths between distinct armed sites with their two participating arm intervals added. Assume no test admits a physical length that is a power of two at least four. The arms are separate actual pair tests as in the leaf-block model, not a new identification of external labels.

Then:
* B cannot have logical circumference at most seven.
* If B has logical circumference at most nine, it must contain a logical octagon with **one or two active slots** on it.

In particular the entirety of the bare leaf-block branch with logical circumference at most nine is excluded. This does not require a bound on the chosen lower prices, real through maxima, or the order of the prospective block B.

## 2. Finite necessary topology classification

A logical four-cycle is impossible: all bare already gives four, and any active edge gives signed cost 2a−b≤2 on the summed interval [a,b], which then includes a dyadic. For a logical octagon the same argument only excludes all-bare octagons and those with at least three active slots. In the following complete enumeration use an explicit separate restriction of **no logical octagon**.

Let C denote the proposed circumference cap, either seven or nine. Start from any K4 subdivision H contained in B. Order the six branch lengths on the pairs 01,02,03,12,13,23. Every branch belongs to a triangle of the K4, hence its positive integral length is at most C−2. The seven nonzero binary cycles in K4 are its four triangles and three quadrilaterals; exclude all assignments whose cycle sums exceed C or equal 4 or 8. The exact finite enumeration has:
- C=7: 5^6=15,625 assignments, 16 survivors, 2 isomorphism classes of length vectors;
- C=9: 7^6=117,649 assignments, 40 survivors, 4 classes.

The representatives for C=7 are (1,1,2,1,2,2), (1,1,2,1,2,3); C=9 adds (1,1,3,3,2,2), (1,2,2,2,3,1). The two extra classes need the explicit octagon-free assumption. Isomorphism of the four branch labels is enough for picking a starting K4 model.

Every finite 2-connected supergraph B of such an H is obtained through some sequence of additions of genuine ears (paths with distinct endpoints in the current graph Q and all interior sites new, allowing a new chord of length one). Indeed a component outside Q must attach to at least two different current sites, because otherwise its sole attachment would be a cutvertex in B. Choose a simple path through that component between two attachments. Once no vertices remain, insert any remaining edges. All intermediate graphs are subgraphs of B.

For each endpoint pair u,v in Q, enumerate the lengths of simple Q-paths between u,v up to C. An allowable ear of integral length r≥1, or r≥2 if uv already exists, must pass these necessary tests on every enumerated length d:
\[
                         d+r\le C,\quad d+r\notin\{4,8\}.
\]
This may overestimate legal ears if some longer paths are omitted; it cannot discard a possible ear in B. Thus exhaustion with sound pruning is sufficient. The branch labels of each new ear's internal sites can be assigned consecutive new integers. No graph isomorphism oracle is needed; deduplication is merely by identical sorted labeled adjacency lists.

### Frozen and restricted bivalents

If a bivalent vertex v of Q has no allowable ear in the current graph with endpoint v, it cannot increase its degree in **any** permissible 2-connected supergraph of Q. To see this, any added incidence to an old vertex is a permissible chord. An added incidence to an outside component would yield an ear starting at v and ending at another old attachment, through a simple path in that component. Its length and tests would be among the necessary ones just enumerated. Thus v remains bivalent. The same observation shows that if the *only* allowable endpoint-ear at v is a chord to a specified old vertex, that chord is the only possible additional incidence in any permissible supergraph.

Call the former vertices frozen. A two-edge Q-path between two frozen bivalents forces at least one of them to be exceptional (unarmed), since with two arms the four logical slots always hit a dyadic. If no one frozen vertex covers every such distance-two pair, the state has no permissible supergraph.

One additional pruning rule handles the otherwise unbounded repeated-ear branch. Suppose Q has four internally disjoint length-three paths \(a-u_i-v_i-b\) between the same distinct poles a,b, with each u_i,v_i still bivalent. For every u_i the only possible added incidence must be the chord u_i b (or none), and for every v_i the only possible added incidence the chord v_i a (or none), as certified by the allowable-ear lists above. Both chords on one path would make a square \(a,u_i,b,v_i,a\). Therefore at least one of its internal vertices remains bivalent in every permissible extension. Select one such vertex per path. Each is a neighbor of a or b; even after dropping the one exceptional bivalent, at least two of the remaining three are neighbors of the same pole. Their two-edge path with the arms is forbidden. This prunes any such set of four paths without placing an a priori size bound on the block.

## 3. Complete finite exhaustion and symbolic price tests

Traverse every allowable ear extension with these two pruning rules, starting at every K4 length representative. Test each unpruned current graph as a possible final B; a necessary condition for it to be final is that its distance-two conflict graph on all bivalents has a vertex cover of size at most one. A graph passing this necessary test is a candidate for the price checks below, not an inferred actual obstruction. Continue exploring all ears whether or not the current graph passes this candidate test.

The full traversals finish: 

| Scope | Current labeled states visited | Frozen prune | Four restricted three-edge paths prune | Largest visited order | Final-candidate graphs |
|---|---:|---:|---:|---:|---:|
| circumference ≤7 | 31 | 22 | 1 | 14 | 4 |
| circumference ≤9, no logical octagon | 38 | 28 | 1 | 14 | 4 |

There is no imposed graph order cutoff; the independent program asserts small integer mask range as a guard rather than treating overflow as a proof. The actual stack empties before such a guard is reached. All four candidate graphs have order eight and exactly three bivalent sites. The same candidate list arises in both traversals.

For each candidate try every one-exception choice of an unarmed bivalent. This covers the fully armed case too since dropping one arm makes the restrictions weaker. Enumerate every bare/active assignment to all block edges and retained arms, treating the active lower endpoint as a free positive integer for each edge. Edges in logical triangles must be bare (any active one already makes the triangle interval hit a dyadic).

Enumerate every simple cycle and every simple path with its two arms as a test template, using its actual participating edge and arm identities. For a particular active assignment group templates by their exact subset A of active slots and record their number t of bare slots. If \(k=|A|>0\), their individual intervals have the form
\[
        [L+t,;2L+k+t],\qquad L=\sum_{e\in A}l_e\ge k .
\]
Their width is at least 2k, regardless of the l_e values. Thus for consecutive recorded t values with gaps at most 2k+1 these intervals meet or are adjacent. A whole such group from t_min to t_max therefore supplies the union interval
\[
        [L+t_{\min},\;2L+k+t_{\max}],
        \qquad \sigma=2t_{\min}-t_{\max}-k .
\]
If \(\sigma\le2\), it hits a dyadic because the lower endpoint is at least three. Every integer in this union is available on **one actual test template**; no prices from different templates are added together. For k=0 simply test each exact bare length. For a single template this is the usual signed-cost test. All conclusions are uniform in the positive unknowns l_e. This finite symbolic merging is why it is unnecessary to search a truncated range of actual prices.

In each of the two traversals the four candidates are eliminated on all 1,536 type/exception assignments: 1,472 individual bare or sign tests and 64 merged-interval tests. The empty search stack, sound ear pruning, and exhaustive price cases establish the theorem. The checks do not purport to count all 2-connected graphs of circumference at most nine without the octagon restriction.

## 4. Consequence for Mabel's patch enrichment

Mabel's [enlargement argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/431c4edf0f9dc1fc10ef8372031bdcc284381cd1/Research/Erdos64/work/astra63/weak_all_pairs.md#where-enlargement-can-fail) under its stated limiting-law, sparsity, order-comparison, weak-price and three-neighbor assumptions says failure to obtain a linear packing of bounded all-pairs patches of circumference at least b requires a fixed finite leaf-block pattern of circumference less than b. All interior bivalent sites of that leaf block have arms, except possibly the joint; arm-pair tests are valid. Such a block contains a K4 subdivision by [the finite-side series-parallel exclusion](https://github.com/EvanDashRust/Conjecture-Killers/blob/431c4edf0f9dc1fc10ef8372031bdcc284381cd1/Research/Erdos64/work/astra63/weak_series_parallel.md).

Take b=8. The finite obstruction would have circumference at most seven, now impossible. Thus, conditional on the previously stated limiting inputs, there exist absolute K,C for which **every sufficiently large actual opening has linearly many vertex-disjoint bounded all-pairs patches, each with logical circumference at least eight**. The constants remain unevaluated and the degree/price thinning occurs under the inherited hypotheses. This strengthens the earlier arbitrary bounded patch supply without claiming that the selected long cycles themselves form a maximum packing. The proof of enrichment takes b=8, not 10.

If trying b=10, the only remaining finite leaf-block exceptional pattern has a logical octagon with one or two active edges. For a fixed chosen interval on such an octagon let A be its summed lower endpoint, D the preceding dyadic, and j=A−D. The summed signed cost is 8−2a where a counts active slots. Avoidance requires \(2j<8-2a\); hence j=1 or 2 for one active slot, and j=1 for two active slots. This is a concrete narrower target than arbitrary small all-pairs patches. We do not dismiss a logical octagon with active slots just because eight is a forbidden *physical* length.

## 5. Verification and limits

[Independent verifier, C=7](Pass417Control.js), [receipt](Pass417Control.json); [octagon-free extension, C=9](Pass417OctagonFreeControl.js), [receipt](Pass417OctagonFreeControl.json). The scripts enumerate all K4 branch lengths, all necessary ear extensions, and all candidate symbolic active/bare assignments. This is a written proof with exact finite verification, not a Lean certification or an absolute upper bound on the original counterexample.

The enriched patch supply and the arbitrary-price pair-density theorem of [Pass 416's second addendum](Pass-416-Second-Addendum.md) constrain the interactions of actual bounded pieces rather than merely their local types. Repeated label pairs and sparse support remain possible under the proved implications. The unrestricted ceiling remains open.
