# Count the circumference of the full folded example

31 December 2026 UTC. Written improvement of the [fold-or-cycle alternative](fold_or_cycle_band.md), using [clean strands](clean_strands.md). The charge below tests the circumference **after** adjoining the merged vertex. It therefore permits the ordinary [two-defect circumference result](paid_extended.md) rather than a further marked search. The cycle hit count is by edges. There is no maximum-degree, connectivity or minimum-order assumption.

## 1. The absolute band

There are absolute finite K,C such that in any finite simple dyadic-free graph G with n sites, d vertices of degree below three, and any edge set Z meeting all simple cycles in the band \([41,K]\),
\[
                              n\le C(d+|Z|).                     \tag{1}
\]
Consequently under sublinear deficiency every maximal packing of **edge-disjoint** cycles in the band has linearly many members. They may share vertices of unbounded degree. The [vertex-disjoint result](fold_or_cycle_band.md#5-unconditional-fixed-band-starting-at-17) beginning at 17 is separate. If the whole degree distributions are uniformly integrable at uniform vertices, the stronger band (1) also gives a positive density of vertex-disjoint members along the sequence by charging the incidences of a putative sublinear hitting set.

K is not evaluated. The proof uses the earlier computer-assisted lower screen but does not require the marked circumference enumeration through 15. All powers in simple cycle tests are at least four.

## 2. A one-exception path test with marked ends

Let C be a finite simple 2-connected graph without squares or octagons. Mark vertices so that every bivalent except possibly one is marked, and no two distinct marks have any simple path of length two or six. Let a,b be distinct marks. Then their simple path-length menu has **difference gcd one or two**, with no size constraint.

To prove this assume all prices agree modulo some \(g>2\), allowing a constant menu. Use [the reduced decomposition](clean_strands.md#decomposition-and-clean-pieces) with poles a,b. The exceptional interior bivalents number at most one. The zero-exception case would make C a path. Thus there is one, introduced at a series node. A bivalent cannot first occur inside a rigid skeleton, whose nonterminal sites have degree at least three in its expansion. Parallel nodes introduce no new sites. The retained tree of nodes whose interiors contain the exception is a single chain, ending at that series node. Every link off the chain is a clean path of length at most three. The root cannot be series since C is 2-connected.

A rigid root would have one hole. By [the single-hole classification](clean_strands.md#the-single-hole-r-node) it has a two-edge passage between its poles, impossible since both are marked. Hence the root is parallel with just one clean bypass. A bypass of length two is forbidden. A bypass of length three has marked bivalent interiors, making a marked pair at distance two from one end. Thus the bypass has length one and a,b are adjacent.

The direct edge between the two marked terminals now excludes a clean bivalent neighbor of either terminal on the other branch, by the two-edge path from the opposite terminal. Look at the first nonseries node on that branch, if there is one.

* If there is none, the other branch is a path with all internal vertices clean except one. Its first and last interior vertices both have to be exceptional. Thus it has length two, impossible.
* Otherwise both intervening flanks have lengths zero or one, since a longer flank would start at an original terminal with a clean bivalent neighbor. Write r for their sum. A parallel node has a clean bypass. If the bypass has length one then \(1\equiv1+r\bmod g\) with \(1\le r\le2\), impossible. Here consecutive parallel nodes require a series node in between. For a longer bypass neither flank can vanish, as the clean first or last site would then be adjacent to an original terminal. But with two unit flanks the first clean site of the bypass has a two-edge path to an original mark, again impossible.
* At a rigid node the single-hole classification gives an actual two-edge path and a five-edge path between its poles. A pole adjacent to an original mark by a unit flank has not thereby become marked. However **neither pole can itself be an original mark**. Each pole has a two-edge path to a clean bivalent of the length-three rung, via the rung end adjacent to both poles. Hence both flanks are unit edges. Using the five-edge path, these flanks and the original terminal edge gives a physical octagon.

This exhausts the possibilities and proves the claim. Both terminal marks are essential here. The [direct marked proof](mixed_movable.md) alone would allow choosing the target pair differently.

## 3. Paying for long passages between two different real sites

Fix \(L\ge4\). First suppose G has **no cycle at all** in \([L,K]\), for a sufficiently large cutoff K depending on L. In particular take \(K>2(L^2+2)\). Use any set Y of vertices and mark each site of \(G-Y\) seeing Y. A family of disjoint open supports missing Y can each supply simple passages between two actual Y labels. Assume the lengths of the available paths on each support are at most \(L^2+2\), include a length at least L, and have difference gcd one or two. The last condition is on one fixed pair at that support. All choices stay in the support between their real ends.

There are \(O_L(|Y|)\) such supports. Equal labels would already close the long path to a forbidden band cycle if the interior is simple and the two sites at the leads are distinct, as they will be here. Repeating an unordered pair would close two long paths into a simple cycle in \([2L,2(L^2+2)]\). Thus for different labels the pair graph on Y is simple. Each simple cycle there lifts independently to a genuine physical cycle, because the open supports are disjoint. Apply [dyadic-step projection](DyadicStepProjection.md) with singleton trees, using the bounded menus and their difference gcd. This proves the count. A path itself need not be a power of two.

Use an inclusion-maximal disjoint family, requiring only a union of at most \(L^2+2\) such paths per support, for a common actual endpoint pair. This restriction costs nothing in an application with bounded integer prices, since one path per price suffices. The covered set R off Y has size \(O_L(|Y|)\). There is no assertion that a small number of **vertices** hitting the original band could be left in Y for this argument. A cycle through a repeated endpoint pair would then be allowed. For an edge hitting set simply delete its edges before starting.

## 4. The stronger alternative

For each fixed \(L\ge4\), use the witnesses of [fold-or-cycle §1](fold_or_cycle_band.md#1-dichotomy), with the additional requirement that the **entire** witness has circumference below L. In particular its order is at most \(F_L=(3L^2+10)^{L^2+3}\), it has at most two bivalents and all other degrees at least three, and on removing its one distinguished vertex it embeds with the specified real exterior incidences. Let t count a maximal system disjoint on the remaining supports, which avoid all low vertices of G. For some \(K_L,C_L\) depending only on L, if G has no cycles in \([L,K_L]\) then
\[
                              n\le C_L(1+d+t).                   \tag{2}
\]

We give the change to [the local limit proof](fold_or_cycle_band.md#3-a-uniform-root-argument-with-only-bounded-physical-tests). Take a contrary sequence with \(d+t=o(n)\) and forbidden upper cutoffs tending to infinity. Form Y as there, including the low sites, the disjoint supports of the stronger tests and a slowly growing high-degree cutoff. Thus \(|Y|=o(n)\). In \(G-Y\) use the flags E for interiors of actual selected power paths at each fixed tested scale as in that proof. Add also **the set R of §3 to the flags**, without deleting its vertices. The added count is \(o(n)\). All local neighborhoods and classes used in the incidence trees are required to avoid the flags. The fixed-radius neighborhood estimate and the order of parameter choices are unchanged.

In a local nonbare short class C having at most one port x, every nonport site has its entire residual star in C. The class is 2-connected, has circumference below L, and every simple path has at most \(L^2\) edges. Off the flags each site has at most one Y neighbor. The sites seeing Y other than x, called marks here, obey the two- and six-step tests and include every bivalent except possibly x. With fewer than two marks, C itself has at most two bivalents and the old pruning already gives a stronger test. Otherwise form J from C by adjoining one new vertex at the marks. Its dyadic avoidance follows from the tested power openings, as in the old proof. It has at most two bivalents.

If J has a cycle of length at least L it must use the extra vertex. Removing that vertex gives an a,b path in C for two distinct marked sites a,b, of length at least \(L-2\). By §2 all the a,b prices have difference gcd one or two. Add the two real incidences to Y on every path. Equal labels are impossible by the forbidden band. Different labels give exactly the menu of §3 with a long price, off all the flags, contradicting maximality of the family defining R. Therefore J itself has circumference below L. [The depth-first pruning](fold_or_cycle_band.md#2-a-finite-pruning-at-one-attachment) passes to a subgraph and preserves this additional upper bound. This yields the excluded stronger witness.

When a nonbare class has two ports and no interior mark, C itself has at most two bivalents. Its original circumference is already below L. As in the one-port case we can designate any old vertex as the deleted vertex in the smaller test. All remaining local conditions are precisely the old ones. The same reciprocal ball-order bound and the same final choice of the scale multiplier r contradict the positive mass on short cycles, proving (2).

## 5. Deduction of (1)

At \(L=41\), no stronger witness exists by the [two-defect circumference result](paid_extended.md). Hence (2) gives \(n\le C_{41}(1+d)\) whenever no cycle lies in the band. We can enlarge \(K_{41}\) past \(C_{41}\). If \(d=0\) and G is nonempty, its order would be at most \(C_{41}\), hence its circumference at most 40. Applying the same result to G itself rules that out. For \(d\ge1\) absorb the additive one. Finally deleting Z costs at most \(2|Z|\) additional low sites. This gives (1) and the packing consequence, since the union of a maximal edge-disjoint family is an edge hitting set and each member costs at most K edges.

The short hand argument of §2 does not require the longer unary run count. For an independent numerical control one can also use that count. After a parallel first entry with unit bypass there are no rigid entries and at most four parallel entries, each followed by one series node with a contribution of at most six edges. Thus total through lengths are at most 27, or 24 for a final series path without a further bypass. The checker relaxes the conditions on these chains and tests marked ends directly. The [local checks](check_full_fold_band.py) and [receipt](check_full_fold_band.txt) exercise the one-exception endpoint calculation and the repeated-pair payment. The proof relies on the written structural and projection arguments and the earlier finite circumference search. None of the new global deductions has proof-assistant certification.
