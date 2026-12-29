# Two missing incidences and linear loss for the mixed factor

29 December 2026 UTC. Written extension of [the triangle-independent mixed factor](mixed_factor.md). The finite part uses the same turn calculations. The linear consequence additionally uses [bounded-degree linear loss](linear_loss.md).

**Finite theorem.** Suppose a nonempty finite simple subcubic graph has a spanning factor of triangles and pentagons, with no edge between different designated triangles. If at most two vertices are bivalent, there is a simple dyadic cycle. In particular even after deleting **any one prescribed seam** from a cubic graph of this type a dyadic remains.

No order comparison or prior connectivity is required. Three bivalents are possible on a single triangle.

## One constrained endpoint

Use exactly the grouping T,P,U and Q in [the mixed proof](mixed_factor.md#real-pieces-and-their-prices). At a socket the missing seam, if absent, is called a hole. It is a bivalent physical vertex. Call a site with any holes defective. A component with just one site has at least three holes since Q is loopless. We may assume a connected graph with at least two sites, using any component of a counterexample.

An ordinary internal turn means any T turn, A at P, or F or J at U. A bad turn means D at P. We use two rules on oriented paths of distinct sites, comparing first by maximum edge count then by fewest bad turns. In both rules allow only ordinary or bad turns, and require a run of seven consecutive P-P edges between consecutive bad turns, where each such edge joins two **ungrouped** P sites. In addition apply one rule at each bad turn.

* In the forward rule, its seven immediately preceding edges are P-P.
* In the reversible rule, either its seven immediately preceding edges are P-P or its seven immediately following edges are P-P.

For the reversible rule one side must have all seven consecutive edges. A total over a combination of both sides would not suffice.

Here are the exact conditions needed to use the endpoint contradiction in the mixed proof for a nonempty class of positive-length paths.

1. Good exits under test at the terminal may be used to extend to a fresh site, including the F or J choice with pentagonal outgoing socket at U. This is required for a bad exit at P only after proving the pure P tail with seven available edges beyond any earlier bad turn.
2. The sole tie-breaking rotation at the later good pivot s is allowed. It deletes the last old bad turn, in a pure P suffix, making both changed turns good and ending at \(x_{s+1}\).
3. The required outgoing sockets at the terminal have seams.

No extra incidence is requested at an older site. In closing an actual circuit there we know the used seams, and the parallel restrictions proven on actual circuits still apply.

For the forward rule this is precisely [the endpoint proof](mixed_factor.md#choosing-an-oriented-path). With the reversible rule an old bad turn strictly inside a suffix still gives a P-P edge there. Indeed if its seven-edge condition uses the following side, all seven are inside the suffix. Otherwise the incoming edge is P-P and, if w is one, the bad turn must be immediately after the pivot. This is the only use of direction in the earlier T and U tests. The estimate \(w\ge7(r-1)\) for r old bad turns in a suffix persists by the separate spacing requirement. The stronger requirement of an actual run between them holds automatically for the forward rule and is preserved by all the moves. Under the P terminal rotation all earlier bad turns retain either their seven preceding edges or their seven following edges. For the latter the segment of seven ends at or before s by separation. The last two bad exits are still legal extensions since all seven preceding edges are available.

Thus any optimum satisfying conditions 1 and 2 in a dyadic-free example must need a hole for at least one tested terminal exit. At that exit we can attach a **fresh pendant pentagon** by one seam and continue one step. The turn is permitted, even in the case of a bad exit since it was tested only after verifying the two spacing requirements. This is an existence claim for the resulting path. It need not remain optimal in the enlarged graph. The added seam is a bridge, so the enlarged graph is dyadic-free and no grouping changes.

## Getting all holes behind the endpoint

If holes are confined to one site, begin at it and use the forward rule. Positive length is possible by connectedness. The start never changes and the end is full, a contradiction. This works also with no holes by choosing any starting site.

Suppose now there are two defective sites X and Y. The following proof allows any numbers of holes there, provided X has an ordinary turn with two live seams to **different** neighbors. With one hole at X this is automatic:

* At T the two live seams have distinct neighbors.
* At P the four live sockets form a path of consecutive sockets, so if no neighboring pair has different destinations then all four go to the same site. This contradicts the double-pair restrictions, including the diagonal test against U.
* At U the F,J pairs are the edges of the complete bipartite graph with classes \(\{l,r\},\{c,z\}\). Deleting a socket leaves a live pair. Either of F or J in a parallel pair gives a hit against any turn at the other site by the table.

Take such a path \(u,X,v\). If Y is u or v, begin at Y, pass through X and end at the other, full neighbor. This supplies the initial path for the final optimization below, on the original graph.

Otherwise optimize with the **forward** rule among paths beginning with \(u,X,v\), fixing these two seams. All tested extensions to fresh sites preserve this beginning. The rotation is necessarily at index \(s\ge7\), hence also preserves it. A needed hole must therefore occur at Y. Continue through that hole into the new pendant pentagon as above, then reverse the path.

The reversed path obeys the reversible rule and begins at the new pentagon. All holes are there, at X, or at Y. Both X and Y are now internal. No bad turn immediately precedes either of them. Y is second. The site preceding X was at index two from zero in the forward path, where no bad turn was allowed. This last observation is why the first optimization used the stronger forward condition.

In either case we have a positive-length path under the reversible rule with fixed start, with every defective site other than the start internal, and with **no bad turn immediately before any of those sites**. Optimize among all paths with just these restrictions in the graph now in use.

* The end must be full. Every extension under test to a fresh site keeps the restrictions, since all defective sites are already on the path.
* In the only required rotation at s, \(x_{s+1}\) is full by the restriction on the predecessor of every defective site. No defective site is lost, nor is any new bad turn created. Earlier bad turns keep exactly the same immediate successors, since the changed edge starts at s and s ceases to be bad. Thus the rotation respects the restrictions as well.

All three endpoint conditions hold, which is impossible. This proves the finite theorem and the stated stronger two-site condition.

## Every subgraph and the linear consequence

Let F be a nonempty subcubic graph with the designated factor and no seam between two triangles, now with an arbitrary number of holes. Suppose F has no dyadic cycle. For every nonempty set of its vertices W,
\[
                         3|W|-2|E(F[W])|\ge3 .                 \tag{1}
\]

Indeed every nonempty union of whole polygons satisfies (1) by the finite assertion. Each partially occupied polygon costs at least two missing incidences along its boundary. Thus a violation with a partial polygon has exactly one such polygon P', spending the entire two-unit allowance. There is no internal seam in P'. Every one of its k occupied vertices has its seam to the union Z of whole polygons in W. In particular Z is nonempty. The deficit of Z is exactly k, so \(k\ge3\). But adjoining the entire P' to Z gives a union of whole polygons of deficit at most \(|P'|-k\le5-k\le2\), impossible.

Let B be the sites of physical degree two in F. Every nonempty vertex set off B has at least three different outside neighbors. Otherwise retain the set and each of its outside neighbors meeting it at least twice. Each retained outside neighbor costs at most one unit of deficit. Each excluded outside neighbor costs exactly one missing incidence. The original sites have all degrees three in F, so this contradicts (1). Since \(|B|\ge3\), completing B to a clique gives a 3-connected host if \(|F|\ge4\). Only B can lose incidences from this host. By [linear loss](linear_loss.md), using maximum degree three in F and treating the three-site case directly,
\[
                            |F|\le C|B|
\]
for some absolute unevaluated C. The finite theorem above does not depend on this limiting result.

In any dyadic-free subcubic graph X let \(b(X)=\sum(3-\deg_X v)\). Take any disjoint packing of triangles and pentagons with no edge between different packed triangles. If it leaves u vertices uncovered, apply the result to the induced union F. Every hole is paid by an original deficiency or an edge to an uncovered vertex. Thus
\[
                         |X|\le u+C(b(X)+3u).                 \tag{2}
\]
In particular a fixed positive fraction is uncovered in a cubic example. The same conclusion on F applies inside any graph when all packed vertices have degree three. The number of exterior incidences then replaces \(3u\) if uncovered degrees are unbounded.

[Finite checks](check_mixed_holes.py) and [receipt](check_mixed_holes.txt) cover the one-hole choices and samples of the path flags, reversal, rotation and extension. They supplement [the physical table and pivot controls](check_mixed_factor.py). They do not give formal verification of the graph argument.

## Formal part

[MixedHoles.lean](MixedHoles.lean) checks the index and protection lemmas for the stronger run rule in Lean 4.36.0 with Std. Reproduce with `lean +leanprover/lean4:v4.36.0 MixedHoles.lean`. The [axioms printout](mixed_holes_lean.txt) has no sorryAx. The edge and bad-turn masks are hypotheses supplied by the path. The file proves their preservation under reversal and the specified extensions and rotations, the initial protected ordering after reversal, and the unique incoming seam calculation. It does not construct the graph, test incidence legality or prove the entire dyadic-cycle conclusion. The [older fused-price lemmas](FusedPrices.lean) accompany the [prior cubic proof](independent_repeats.md).
