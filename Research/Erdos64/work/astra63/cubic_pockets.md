# Cubic graphs with bounded sets behind two vertices

**Written transfer, conditional on the cited geometric arguments.** This is a local version of the [linear loss theorem](linear_loss.md). It does not assume that the one-defect minimum grows or is infinite. In particular it applies to hosts of arbitrarily large order even if a counterexample exists. The hypothesis needed at bounded pieces is explicit below. It is not the full conjecture on the host.

All graphs are simple and finite unless taking a limit. Dyadic means a power of two at least four, lengths count edges, and paths and cycles are simple. For a set U, \(\partial U\) is the set of vertices outside U with a neighbor in U. Fix an integer \(B\ge1\).

## Two local conditions

Use a subcubic dyadic-free graph X, with Z containing all vertices of degree below three. Use the following tests, both on finite physical subgraphs of X.

* **Detour.** On every 2-connected subgraph of order at most \(3B+2\), with two distinct specified terminals and all nonterminals cubic in the subgraph, the longest simple terminal path has length at least twice the shortest plus one.
* **Opening.** Suppose a connected nonempty U has at most B vertices, all of degree three in X, two outside neighbors x,y, and one edge to each. Then there is a simple x,y passage of dyadic length with interior in U, using just those two edges and edges in U.

For the detour hypothesis one may alternatively check **plus three** on subgraphs through order \(B+2\), with the same roots and degree convention. This suffices in the proof in place of plus one through \(3B+2\). The reduction is in [marked detours](pocket_geodesics.md#marked-detours).

The condition about outside neighbors requires exactly two distinct vertices. For the opening, their tips in U are distinct if X is a subgraph of a bridgeless cubic host and U retains all incidences. Indeed coincident tips would leave a nonempty part of U behind the one remaining tip edge, as a singleton U could not have degree three.

One can weaken the opening test further. In a band the two tips inside such a rung are distinct, so every nonunit price used is at least three. It suffices to require that the sum of **two** passage prices, possibly equal, be dyadic. The same passage need not provide either price in isolation as a power. The [two-image proof and the cubic constructions](pocket_amplification.md) establish this and give a version staying entirely in the bridgeless cubic class.

Both tests are local even when \(|X|\) is much larger than the [one-defect minimum](terminal_comparison.md) N. Failure gives an actual small obstruction as follows.

* A failed detour test on t vertices gives \(N\le t-2\le3B\), by the computer-assisted [detour equivalence](detour_margin.md). For the alternative plus-three test its failure gives \(N\le t-2\le B\) by the [three-edge theorem](full_third.md). These uses of the earlier theorems are confined to the alternative in case of failure.
* In a bridgeless cubic host, failure of an opening gives a one-defect graph of order \(|U|+1\le B+1\). Keep U and add a fresh bivalent at its two distinct tips. Any dyadic using that bivalent would open to exactly the required passage. One avoiding it would lie in U. All old degrees are three and the new graph is simple.

For a connected bridgeless cubic host H with \(|H|>3B+2\), all these tests actually take place on physical two-edge shores. In a tested 2-connected subgraph only the terminals can have degree below three. A proper vertex set has physical cut at least two, so both terminals must have degree two there, the cut is exactly two, and there is no omitted internal edge. The opening test already specifies the two edges.

Consequently at a fixed one-defect minimum \(N>3B\) both tests hold in any bridgeless cubic graph without dyadics. They also hold under just an exclusion of one-defect obstructions through order \(3B\). For failed tests the usual identification of the bivalents in two disjoint copies gives minimum degree three with at most \(6B-1\) vertices. If there was no bivalent, use the graph directly. This last comparison is in the unrestricted degree class. In particular, at a minimum-order counterexample to the original problem, of order \(>6B-1\), failure of either test is a strict decrease, even if the small graph produced is not cubic.

Using instead the plus-three option, both tests needed for that version hold whenever \(N>B+1\). At a least unrestricted counterexample of order \(>2B+1\), failure gives a strict order decrease. The opening failure in fact gives a cubic example of order at most \(2B+2\) by joining the two bivalents with a bridge. This cubic comparison may introduce a bridge, while the unrestricted identification comparison may introduce degree four.

## The bound

**Theorem.** There is a constant \(C_B\) such that if X passes both tests and every connected nonempty \(U\subseteq X-Z\) has
\[
 |\partial_X U|\ge2,\qquad |\partial_X U|=2\ \Longrightarrow\ |U|\le B,
                                                               \tag{1}
\]
then
\[
                         |X|\le C_B(1+|Z|).                   \tag{2}
\]
The constants are not evaluated. No order comparison is used in (2) once the stated tests are assumed. In particular we do not infer that any specific finite graph has order above the threshold. The [earlier density bound](low_density.md) treats arbitrarily large degrees but requires \(|X|\le N\). Here the degree bound is three and all local requirements have sizes prescribed by B, independent of \(|X|\).

When passing to any subgraph, mark its retained old marks and every vertex losing an incidence. Then (1) persists, and the tests hold on all needed pieces. For the detour test this is ordinary subgraph containment. For the opening test every vertex of U must have degree three in the subgraph, hence its whole star was retained. A possibly disconnected nonempty U avoiding marks has at least two outside neighbors. If just two, each connected component sees both and there are at most three components by the degree bound. Its order is therefore at most \(K=3B\). In the arguments below a bounded region behind two vertices always refers to this bound. No bound applies to a region containing a loss.

## Reduction on physical edge cuts

Here is a host interpretation with no possible vacuity from comparing a large graph to N. Fix B and let H be a bridgeless connected cubic graph with no dyadic. If a local test fails take the small obstruction above. Otherwise let \(Z\) have at least three vertices. Write t for a maximum packing by vertex-disjoint connected sets \(U\subseteq H-Z\) with \(|\partial_H U|=2\) and \(|U|>B\). Then
\[
                        |H|\le C_B(1+|Z|+3t).                 \tag{3}
\]
Indeed H is 2-connected since a cutvertex of a cubic graph would give a bridge. Every nonempty set avoiding Z has at least two neighbors. Choose a maximal disjoint collection of inclusion-minimal eligible sets, marking one site in each and both its outside neighbors. Any remaining eligible set contains a minimal eligible set, which must meet a chosen one. Avoiding its two marked neighbors forces containment, and minimality then forces equality, impossible by the new mark. Apply (2).

Each such U gives a physical connected **two-edge shore**. Its two outside neighbors x,y each have one or two edges into U. Three at x, for example, would put \(U\cup\{x\}\) behind y with another outside vertex surviving, violating 2-connectivity. Add to U precisely those of x,y with two edges into U. The resulting S has edge cut at most two, since each of x,y can cost at most one cut edge, and is proper by \(|Z|\ge3\). Bridgelessness gives equality. The complement is connected by the same cut count. The two ports in S are distinct by 2-connectivity and the fact that a singleton has cut three. Their internal degrees are two and the other internal degrees are three.

These closed shores admit disjoint thinning by a constant factor. Two different U's cannot add the same vertex since each would need two incidences there. If an added vertex of one lies in another U, there is an edge between the two original sets. For each U there are at most two such other sets because they contain distinct members of its two-vertex boundary. Thus three colors suffice. Taking three initial marks gives constants \(c_B>0,D_B<\infty\) such that, for sufficiently large H, there are at least \(c_B|H|\) **vertex-disjoint** two-edge shores with
\[
                                B<|S|\le D_B .               \tag{4}
\]
For the upper size bound retain the smaller half of the disjoint family and use its total order at most \(|H|\).

In particular there is an absolute ceiling depending only on B for such hosts if every two-edge cut has a side of order at most B. Take \(|Z|=B+3\). The S produced from any U in (3) leaves at least \(B+1\) sites outside, impossible. This ceiling applies even if a minimum-cardinality truncated-degree core has fixed order. No assumption about its placement is needed. Conversely, (4) only gives a supply of actual bounded two-shores. It need not make a minimum core grow. For instance, if \(B\ge2451\), a shore in (4) itself qualifies for the truncated-degree inequality, since \(b(S)=2\) and \(|S|/(100\log_2(2|S|))\ge2\) from 2452 onward. A minimum core can be smaller still.

## Proof of (2)

The changes to the geometric input are proved in [the pocket and geodesic lemmas](pocket_geodesics.md) and [the limit and fan lemmas](pocket_limits.md). The former includes the modifications for ordinary physical geodesics with no test of growing order. The latter handles the particular risk that a near-minimum cut in the linkage argument might contain many unrelated small regions. We detail the transfer to the final cycle.

Suppose (2) fails along a sequence, with \(n=|X|\to\infty,\ |Z|=o(n)\). Components contain marks by (1), so for any fixed t at most \(t|Z|\) sites lie in components of order at most t. A uniform vertex limit is thus infinite and, by [the limit lemma](pocket_limits.md), one-ended and 2-connected with an infinite 3-connected skeleton obtained by suppressing bounded regions. In particular the limit contains arbitrarily long even cycles. Indeed take distant skeleton vertices and three internally disjoint paths between them, lifting each through its private regions. Two paths have the same parity. To justify finite Menger in the skeleton, start with one path. For each interior vertex add a path avoiding it. For each pair consisting of that vertex and an internal vertex of its avoiding path, include a path avoiding both. For nonadjacent ends this finite union has no separator of size at most two.

Consequently, for any fixed l a uniform root sees an even cycle of length at least l in a fixed-radius ball with probability at least \(1/2\) for all sufficiently large members of the sequence. Use a maximal disjoint family of witness balls, losing only a constant factor by bounded degree. For \(L\to\infty\) sufficiently slowly, a packing of disjoint even cycles of length at least L maximizing total order m therefore satisfies
\[
                        |Z|=o(m),\qquad q\le m/L=o(m)
\]
where q is the number of packed cycles, or rims. Indeed use each l only when the total lower bound from its witness balls tends to infinity and dominates \(|Z|\) by a factor of at least l. Let A be the union of the rims.

The [modified three-fan argument](pocket_limits.md) and [fan packing bound](fan_packing.md) give
\[
                   \lim_{R\to\infty}\limsup p_R/m=0,          \tag{5}
\]
where \(p_R\) counts a maximum number of vertex-disjoint paths with different endpoints in A, interiors off A, visiting distance at least R from A. If this failed, taking \(R\to\infty\) along a subsequence and \(b\to\infty\) with \(3^b=o(R)\) gives linearly many disjoint bounded patches, each with three disjoint private paths to A of lengths at least b. For each pair use a pair of internal transits differing by two, with both prices bounded in terms of the patch size. The three ear prices are at least \(2b\) and the largest at most twice the sum of the other two eventually. The fan packing bound gives \(O(m/L+m b^{-2/9}\log^{14/3}(2b))=o(m)\), a contradiction.

Follow [linear loss, from the rims onward](linear_loss.md#a-limit-seen-from-the-rims) with [its review](linear_review.md). Here are the uses of the host hypothesis and the change at each.

1. The transversal of the remote A–A paths in (5) and removal of components and single-neighbor parts off A cost \(O(\alpha m)+o(m)\) marked sites for each fixed small tolerance \(\alpha\). Any nonempty single-neighbor part must contain a mark, by (1) including all incurred losses. Components missing A are first discarded. Every retained off-rim vertex has a two-fan to A and so lies at bounded distance from A. The bounded-degree order estimate and subsequent splitting are as in the cited argument. In particular the absolute bivalent tolerance of the physical expander input yields marked or cut endpoint count \(O(\alpha m)+o(m)\) with coefficient independent of the distance threshold. The block-forest charge needs only the same single-neighbor fact.
2. At a uniform rim site the limit with these cut flags has mass transport on the union of the visible lines. Every fixed ball misses original marks, so (1) and both local tests transfer. The [finite charge for ends](escape_paths.md#what-a-path-root-sees) gives at most two ends of the graph and of every off-line component. The argument uses the cut flags and their probabilities, without a two-neighbor exclusion. The cutvertex and two-ended conclusions in [the limit lemma](pocket_limits.md) apply. In the two-ended case with just one line, the needed local maximality follows exactly as below. In the one-ended case [the one-ended line theorem](line_root_one_end.md) gives a single line. Two or more lines in the two-ended case were already excluded. A lengthening substitution on a single visible line gives a bounded witness with positive probability. Test it avoiding every marked rim site outside its interval. Disjoint thinning gives linearly many such witnesses, so two of one type work on one rim by \(q=o(m)\). Using both preserves evenness and lengthens the packing. Thus the line is locally longest, also excluding the two-ended case.
3. The [modified sparse-ends argument](pocket_geodesics.md) now gives metric speed \(v<1/2\) almost surely. The hypotheses for its finite pieces hold by transferring one extra layer of each fixed ball, so every interior incidence is retained. The boundary charge remains the actual set of vertices losing incidences.

For the last step open each finite rim by deleting one edge and use the oriented path left by this deletion. The law at a uniform path site of a rim sampled proportionally to its length has the same limiting barycenter as the uniform rim law. The opened endpoints cost \(O_r(q/m)\) at fixed radius r, and visibility of a second rim has probability tending to zero by uniqueness of the line and exhaustion by fixed order windows. As justified in [the final selection](linear_loss.md#getting-one-actual-cycle), pass to a limiting law of individual-rim measures and select a point of its support giving full measure to the listed graph properties. Stationarity holds on each support measure by the one-step shift with vanishing endpoint cost. In particular its mean speed is below \(1/2\). Approximate that support point by actual *individual* opened rims. The [ambient tile interpolation](ambient_tiles.md#costs-and-exactness) gives every odd length between \((\mathbb E v+\varepsilon)a\) and \((1-\varepsilon)a\), for \(a\) the length of the chosen opened rim. For small fixed \(\varepsilon\), the greatest power D at most \((1-\varepsilon)a+1\) has \(D-1\) in this interval for large a. Restoring the deleted edge closes one physical dyadic cycle. This proves (2).

## Scope

The [small topology checker](check_cubic_pockets.py) verifies the threshold by integer arithmetic, the shore conversion and overlaps, and the trimmed near-minimizer calculation on four explicit cubic fixtures. The fixtures contain squares. They test only the finite structural statements, where cycle exclusion is unnecessary. At zero starts and zero marks the untrimmed union in the largest fixture has six outside neighbors, while the trimmed one has zero, as recorded in the [receipt](check_cubic_pockets.txt).

The transfer is written mathematics with the cited earlier written dependencies, without an evaluated threshold or a top-level Lean certificate. A test failure produces a finite decrease under the order comparisons stated above. A successful test permits the order-independent conclusion (2). Neither outcome proves that every finite least counterexample must satisfy an asymptotic order hypothesis. At a minimum within the cubic class alone one cannot substitute an unrestricted-degree obstruction without tracking that change of class.
