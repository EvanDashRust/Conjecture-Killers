# Pass 802 — exact seven-cut rooted order cap, for all leaf degrees 3–7

**Primary exact closure and separate literal full-bank replay complete.** The width-six cap 18 of Pass 799 extends to a rooted width-seven cap of **19 physical vertices** in the triangle-free branch, with no cubic assumption. The order certificate has 1,628 equality classes and 12,977 distinct productions; the dependency graph is acyclic and every state has a unique physical order. The separate seven-cut literal full-bank replay is now complete and reproduced every production, with zero missing parents. No Lean proof or unrestricted ceiling is asserted.

## 1. Exact rooted fragment theorem

Take a finite simple physical fragment with labelled pending edge stubs. Every vertex has physical degree at least three including the pending stubs. It has a rooted binary carving parse such that all cut sizes, including individual leaf degrees and the final boundary, are at most seven. Disconnected intermediate shores are allowed. Suppose the physical internal graph has no cycles of length 3, 4, 8 or 16.

**Theorem.** The fragment has at most 19 vertices. More precisely:
 
| Final boundary | Exact states | Maximum physical order |
|---:|---:|---:|
| 0,1,2 | 0 | — |
| 3 | 1 | 1 |
| 4 | 2 | 2 |
| 5 | 7 | 15 |
| 6 | 89 | 18 |
| 7 | 1,529 | 19 |

The proof uses the exact path-family matching grammar and compositional target-complement **equality** of Pass 799, for targets {3,4,8,16}, lengths truncated at 15, and cut limit seven. There is no dominance quotient, approximation, terminal pruning, or unknown graph-order cap. A leaf may have degree 3, 4, 5, 6 or 7. The exhaustive join loop includes **zero-edge joins**, so there is no unproved premise that shores are connected.

For each state pair, choose each admissible number of joined stubs, choose all subsets, and enumerate all compatible ordered pairings of those stubs. Two crossing edges cannot duplicate an actual physical edge or form a target via the corresponding paths. The union of compatible unordered-pair assignments must have cardinality at least the number of unordered pairs selected: this is only a necessary prefilter, followed by the complete assignment CSP. Every surviving pairing is checked by the full alternating matching grammar (including cycles using four or six crossing edges), and the parent path-family vector is exactly computed. State canonicalization preserves the physical endpoint partition. Equality of target-complement masks under permutation is compositional by the proof in Pass 799, so canonical identification and eliminating duplicate labelled signatures lose no target-free possible parent state. The permutation map is precomputed, complement signatures and raw-mask sums are cached, and equivalent labelled assignments are deduplicated before full joins. These are speedups, not additional reductions.

Primary closure:
- 1,628 states, all rows processed; 1,326,006 unordered state pairs; 5,286,931 admissible pair/cut sizes.
- 12,047,008 assignment-CSP nodes; 44,480,196 pair-conflict prunes; 334,996 equivalent assignments deduplicated; 47,596 distinct labelled joins traced; 38,919 accepted.
- All five leaf types included. 12,977 distinct productions, no target-free cut 0, 1 or 2. No time or size cap reached.
- An independent calculation of the production dependency graph finds no cycle; minimum and maximum physical order agree for every state and match the order of its first recorded realization.

In particular the 19-site cap is on *physical fragment order*, not the number of states and not just the absence of a completed width-seven graph. The prior Pass 168 theorem used a smaller dominated cover to rule out the empty cut; we need exact equality and the production graph to bound every rooted fragment's order. The same optimized code at width six reproduces all 90 exact state keys and all 297 productions of Pass 799. The new separate literal ordered-assignment checker also reproduces the entire width-six control bank (1,645 distinct traces, 299,283 matching-pattern visits, 297 productions).

The independent replay constructs alternating matching component tables by an explicit walk, independently from the primary component-table builder, computes path-family sums by literal lists of lengths, and independently enumerates chosen subsets using precomputed raw pair-compatibility masks. It checked all 1,326,006 unordered pairs and 5,286,931 pair/cut sizes, 47,596 distinct labelled joins, 38,919 accepted, and 15,180,703 nonzero pattern visits using 34 independent trace tables. All 12,977 productions were reproduced exactly; zero missing parents, no time cap reached. The earlier direct per-join literal trace prefix (155 rows, 5,685 reproduced productions, 9,515,375 pattern visits, zero missing) was capped for runtime and superseded by this full independent trace-table replay.

The supplied compact order certificate records all state IDs, actual cut counts, first productions, orders and complete production list. The standalone checker independently regenerates the equality bank; the optional primary-only flag skips the second full-bank audit, not the proof of acyclic order.

## 2. Triple-restoration congestion in every triangle-free true minimum

Use the setting of Passes 798–801: the actual 2-connected true minimum H, order n≤2N, genuine original low sites f≤1, with Mabel's all-scale and common-forest bounds. Take any carving tree T. Let b count its actual graph cuts with more than seven edges, let t be the size of any real triangle transversal, and mark both endpoints of every bad cut plus the actual leaves for triangle-transversal and original low sites. Write μ≤2b+t+f.

Every off-hull rooted branch has full degree at least three counting its pending actual ports, no triangle because every triangle hits a marked leaf, and every cut ≤7. The exact cap above therefore bounds it by 19 vertices. Original degree above seven is already marked by its own bad pendant cut. At most 2μ special hull nodes cost at most \(2\mu(1+3\cdot19)=116\mu\) real vertices after removing attached off-hull arms. The remaining ≤2μ corridors have slabs of order ≤19, actual prefix cuts ≤7 and exterior edge boundary ≤14 per corridor, total exposed sites ≤28μ. The carving geometry proof is identical to Pass 799. It does not presume any bound on the length of a two-ended corridor.

Apply the stronger **local degree-free** cover and common-forest theorem of Pass 801 with k=7 and K=19 (the crossing-edge count gives a crossing-vertex cover of no larger size). For μ≤n/232 we get
\[
 n-116\mu\le C\sqrt{n\mu\log(2+n/\mu)}.
\]
Here C incorporates the unevaluated fixed local coefficient F_7(19), with the trivial larger μ cases absorbed directly. It follows that
\[
 \boxed{n\le C'(1+2b+t+f).}
\]
An individual proper corridor has \(O(\sqrt{n\log n})\) order if exposure is bounded, and if it is itself 2-connected, its order has an absolute local bound by Pass 801.

In particular **every** carving tree of a growing triangle-free true minimum must have linearly many actual cuts with at least eight edges, with no separate noncubic-vertex charge. In a triangle-free subcubic minimum use Pass 796's width-five shallow base tree, then restore actual long inward/deep horizontal edges. Every such bad cut must carry **at least three** restored edges across the very same tree cut. Merely a pair of reconnections overlapping along any cut cannot account for this obstruction. The prior width-six theorem forced two; the new rooted cap raises the simultaneous overlap requirement to three. In a general graph a large triangle transversal remains a genuine alternative.

## 3. Limits and next question

The local order cap is an unconditional finite combinatorial statement under its explicit fragment premises. The global congestion conclusion retains the true-minimum all-scale/common-forest hypotheses. It does not bound the number of overloaded tree cuts or triangle material absolutely, and does not yet show a universal radial expansion factor or move the unrestricted radius floor. The strategic target is to prove that triple crossing congestion is impossible or too expensive in a true minimum, rather than merely enumerating larger unknown graphs.

See check_pass_802.js, check_pass_802.txt, and Pass-802-order-certificate.json. No external replay scripts were executed.
