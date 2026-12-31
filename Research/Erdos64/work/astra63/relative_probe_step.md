# One repeated microscopic price difference suffices

31 December 2026 UTC. This gives a direct route to the exact divisor of [the tight matching proof](tight_two_pole_ladders.md) in a setting with a true interval reserve. The test of [reserved arcs §1](reserved_arcs.md#1-holding-private-regions) is used once per attempted list. There is no need to extract independent savings of macroscopic span before looking for the divisor. In particular there is **no lower bound on the new scale in terms of the logarithm of the ambient order**.

## 1. Setup

Let \(Z\to\infty\), \(Z\le n\). The ambient graph is simple and dyadic-free of order n. Take a simple cycle C of length
\[
                              m=n Z^{-o(1)}
\]
in a physical graph F obtained by deleting sites and edges with total deletion and edge-cover cost \(O(n/Z)\). Use the original graph for degree checks. Suppose the original low count is \(O(n/Z)\). There is one initial graph in F meeting C on a nonempty closed arc with distinct ends which it contains. The graph avoids the rest of C except for these ends and offers every price in some consecutive interval of width \(H_0\to\infty\) between those ends. We may shrink that interval to have \(H_0\le\log(2Z)\). Its order is at most \(n/Z^\beta\), with \(\beta>0\) a sufficiently small fixed constant specified below.

For this note suppose the [exterior adjustment](reserved_arcs.md#1-holding-private-regions) is available on every cycle C′ differing from C by \(O(n/Z^\beta)\) edges. We require only the following conclusion for disjoint private regions of F on C′ with a total of \(O(Z^\beta)\) arcs and total order \(O(n/Z^\beta)\). Taken in their **actual boundary pairing on C′**, the combined prices cannot contain an interval of width \(n/Z^{30\beta}\). With the original order restriction \(n\le 2N\), this follows for sufficiently small \(\beta\). Indeed the block at C has \(O(1+n/Z)\) low sites by the one-contact component count in [the reserve placement](small_star_circumference.md#2-getting-the-reserve-and-exact-setting). Thus by [two-connected diameter](biconnected_diameter.md#1-claim) it has diameter \(O(n/Z^\lambda)\) with absolute \(0<\lambda\le1/4\). The block remains the same since an edge is shared. Use
\[
                      0<\beta\le\lambda/1000 .
\]
In the cited test \(W=n Z^{-o(1)}\) up to a constant and the exterior cutoff is \(O(n Z^{-\lambda/2+o(1)})\). Both the order and arc allowances therefore hold. This is a use of the parameter-free one-step estimate there. A version with no ambient order bound and a local comparison is considered separately.

Take fixed
\[
   0<\nu<\min(10^{-8},\beta/10^4),\qquad
   0<\theta\le\nu/10^9,\qquad Q=\lceil Z^{2\nu}\rceil .
\]
Use [universally variable supports](microscopic_transfer.md#1-data-and-claim) inside F, disjoint from the initial reserve. Each contains and meets C just in at most twenty disjoint closed intervals, each with two different ends. Each support has at most Q vertices. At any order and directions of these intervals in a current tour there must be an activation making one circuit, at two different prices in **one common pairing** of these ends. As in that definition the choice of pairing can depend on the tour.

## 2. Two possibilities

One of these holds for large Z.

1. Every pairwise vertex-disjoint collection of such supports, counting their cycle sites too, has size at most \(n/Z^{\beta/50}\).
2. On a simple cycle differing from C by \(O(n/Z^\beta)\) edges, outside new protected regions of order \(O(n/Z^\beta)\) and with \(O(Z^{2\nu})\) protected arcs, there is an integer
\[
                             H_0+1<e\le Q
\]
dividing every difference between two actual F states on a region of order at most \(n/Z^{30\beta}\), avoiding these protections, with at most six real disjoint arcs of the final cycle as in [simultaneous changes §2](simultaneous_changes.md#2-physical-setup). Each state is a collection of disjoint paths in the region, with the same pairing for the two states, giving one circuit with the unchanged exterior. Differences are unrestricted within this volume.

The first statement is only about **small** supports. The second statement includes much larger supports. There is no assumption that those larger supports are simultaneously compatible.

## 3. A single progression

Suppose case 1 fails. Partition the complementary run of C outside the initial reserve into \(O(Z^\beta)\) blocks of length at most \(\lfloor n/Z^\beta\rfloor\) sites. Do not split the arc of any selected support, using greedy packing with each such arc as an item. Each item has at most Q sites and the whole family is site-disjoint. Some list of at most twenty blocks contains all arcs of at least
\[
                               c\,n/Z^{(20+1/50)\beta}
\]
members for an absolute \(c>0\), by grouping according to the set of blocks used. Retain \(\lfloor n/Z^{21\beta}\rfloor\) of them. This count grows since \(Z\le n\).

Use just those blocks and supports as one region. Their total order is at most
\[
                     20n/Z^\beta+Q n/Z^{21\beta}=O(n/Z^\beta).
\]
Activate the supports one by one. Future supports remain untouched. The two choices retained at each step have a common pairing and therefore leave the same future order of unchanged segments, up to reversal of the whole cycle. One can equivalently fix one state at each step and vary them all at the end: replacing paths by others in the same pairing keeps the same connected circuit on contracting the chosen paths. Distinct supports have no interior intersection. Thus all the binary choices are simultaneous. Cutting away the outside strands of the selected blocks leaves disjoint paths of one common pairing within the region. There is no internal closed component since the circuit is connected and the original reserve remains outside. The region now meets that circuit in as many arcs as there were blocks. This is its new pairing, which need not be the old pairing of the block ends.

Each activation difference is an integer in \([1,Q]\), taking the higher price second. At least
\[
                             k\ge n/Z^{22\beta}
\]
of them have one common value \(d\le Q\), since \(2\nu<\beta\). This is a genuine progression of k steps d. Fix all other choices and take the lowest price of this progression as reference. The changed cycle shares all but \(O(n/Z^\beta)\) edges with C. Both this region and the initial reserve are now protected.

## 4. Greedy residue growth

Work modulo d, with S initially the residue interval \(0,\ldots,H_0\) suppressing a common translation. Whenever a permitted further region and two states have price difference a with \(S+a\not\subseteq S\), freeze this region in that same new pairing, take the lower price for the current cycle, and replace S by \(S+\{0,a\}\). The choice of sign is harmless because the residue set and its translate have equal size. At most d steps are possible since every operation increases cardinality.

At all times the earlier active regions remain independent by their fixed pairings, as in [the greedy construction](simultaneous_changes.md#3-greedy-choice-under-a-fixed-volume-bound). The added order and edge cost is \(O(Q n/Z^{30\beta})\), and the additional prices outside the primary progression have total diameter at most \(H_0+Qn/Z^{30\beta}=o(kd)\). If S ever covers every residue, take any integer from the largest additional price to the smallest additional price plus kd, translating by the first primary price. Choose an additional price with that residue, and add the required number of actual d steps. This gives a full integer interval much wider than \(n/Z^{30\beta}\) in the common pairing, contrary to the exterior test in §1. This includes the initial stage, so \(d>H_0+1\).

At termination the attainable set S is nonempty and proper, and every allowed further price difference belongs to its stabilizer. That subgroup consists of the multiples of one divisor e of d. If \(e\le H_0+1\), then S containing \(H_0+1\) consecutive residues and invariant under that subgroup would fill the whole group. Hence \(e>H_0+1\), giving case 2. The step count, residue growth and volume all concern genuine successive reservations.

[Finite controls](check_relative_probe.py) and [receipt](check_relative_probe.txt) check the residue stabilization and lifting, the scale arithmetic, and the six-choice identity in [the short-menu reduction](relative_small_projection.md).
