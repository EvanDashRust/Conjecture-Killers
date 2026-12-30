# Tight true maximum prices between any two disjoint logical paths

30 December 2026 UTC. This is a written strengthening of the [Pass 538 addendum](https://github.com/EvanDashRust/Conjecture-Killers/blob/f207bcf9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-538-addendum.md) using [the clipped route bound](clipped_routes.md), [a two-interval cut](arbitrary_ladder_matching.md#a-geometric-cutting-calculation), the [adjustable projection](adjustable_projection.md) and [bare loss](embedded_loss.md). In particular for bounded degree the price threshold on a positive-density set of the macroscopic crossings can be **constant**, uniformly in M, even in arbitrary order. There is no W or V assumption.

## 1. Statement

Take a proper rigid opening in an ordinary derivation below the one-defect minimum N. Also allow the enclosed or bounded-excess roots of [clipped routes](clipped_routes.md#1-scope). Let M be the maximum opened logical circumference in the derivation, increased to three. Fix two disjoint simple logical paths P,Q in this opening. They need not lie on the same circuit or be extremal. The rails in the following arguments are P,Q.

Take any family of pairwise vertex-disjoint logical paths joining P to Q with open interiors off both, including direct edges. We call these rungs. Set \(p_i\) equal to the true maximum price of rung i, summing all its slot maxima. Take \(H\ge2\), and define
\[
                  F(H)=H^{-2/9}\log_2^{14/3}(2H).
\]
We have
\[
 \begin{split}
   \#\{i:p_i\ge H,\ \text{some slot nonbare on }i\}
                                &\le C(1+M F(H)),            \tag{1}\\
   \#\{i:p_i\ge H\}             &\le C_\Delta(1+M F(H))
                    \qquad\text{at logical degree }\le\Delta. \tag{2}
 \end{split}
\]

Here \(\Delta\) is needed only on the logical graph of this one opening. There is no bound on the degree inside any slot. The first assertion is independent of both degrees. Its proof gives a more general version below. Formula (6) supplies a high-degree obstruction when a large bare family survives.

## 2. Cut at every scale before projecting

Write \(J,C_0\) for absolute constants such that every simple logical path has total maximum bill at most \(C_0M\) upon dropping at most J slots. This is the crucial qualification on the opening.

A simple path using whole rungs of cost at least D therefore contains at most
\[
                            a_D=J+C_0M/D
\]
of them. Indeed a dropped slot can meet at most one such rung in an edge. For prices above M an increasing or decreasing subsequence of size at least the square root of the count, read in the two orders on P,Q, gives one simple zigzag path, just as in [Vivian's argument](https://github.com/EvanDashRust/Conjecture-Killers/blob/f207bcf9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-538-addendum.md). Thus there are at most \(a_M^2=O(1)\) such rungs, including all choices of type.

For \(2\le D\le M\) take one price class \([D,2D)\) of rungs counted in (1). For every unordered pair take both its closed P interval between tips and its closed Q interval between tips as one object. A collection disjoint on both rails has size at most \(a_D/2\). Replace the indicated P intervals simultaneously by the two rungs and intervening Q portion each. The result is a single simple logical path between the old P ends using every one of those rungs. It is immaterial that unrelated Q intervals may appear in a completely different order.

The [two-interval transversal](arbitrary_ladder_matching.md#a-geometric-cutting-calculation) gives \(O(a_D)\) sites meeting every object. Discard rungs with a tip there, at most one per cut site. Cut the rails at these sites. **Each remaining pair of pieces carries at most one rung of the class.** This is the reason for using two intervals per object, including at heavy concentrations on one pair of rails.

Further subdivide P,Q at their J exceptional slots each and into bins of consecutive vertices with summed true maximum of internal edges at most D. Greedily skip an edge whenever its inclusion would overflow, paying for the break by the preceding bin and this edge. These charges are disjoint on each rail. The number of bins, allowing singletons, is
\[
                         O(a_D+M/D+1)=O(M/D).
\]
Every retained class rung connects a distinct unordered pair of bins. Realize all bins with one arbitrary physical choice at each internal slot. On each rung keep any actual unit change from a nonbare slot, fixing every other choice. Both prices are at most \(2D\). Different rungs have disjoint supports, including the tips, and their only contacts with realized bins are at those tips. Thus [adjustable projection](adjustable_projection.md) with size parameter \(2D\) gives
\[
           O\big((M/D)D^{7/9}\log_2^{14/3}(2D)\big)            \tag{3}
\]
edges on the bins. The physical binary choice used for projection need not attain the whole maximum used in the earlier detour. These are separate tests on the same private paths.

Add the \(O(M/D)\) losses, then sum over dyadic floors from \(H/2\) through M, adjusting the constants for small H. The geometric factor absorbs the logarithms of successive ratios, proving (1). The proof also works for designated private rungs with a price \(p_i\) on the stated logical path, possibly below its maximum, and an additional pair of options of difference one or two at price \(O(p_i)\) on that private support, preserving the same two tips. Use a fixed physical realization of each bin missing the open options.

## 3. A long bare family pays by activation or damage

Let k rungs be entirely bare and have lengths in \([D,2D)\), \(H/2\le D\le M\). Every bare rung has length \(O(M)\), and (as above) the prices above M may be removed first. Let \(0<\theta<1/8\), and suppose D is sufficiently large depending on \(\theta\). On each rung use as middle sites those internal sites at least \(d=\lfloor\theta D\rfloor\) edges from both tips. Call their union A. Delete initially the rails and all remaining nonmiddle sites of the rungs, forming a set \(Z_0\) of size at most \(C_2M+2kd\) since the rails have length \(O(M)\). We can count the surviving marker ends separately.

In the remaining graph, let t be the maximum number of vertex-disjoint paths with distinct ends in A, open interiors off A and at least one nonbare edge each. Every path touches the original rungs only at those two ends. Keep greedily at least \(t/(4D+1)\) of them with disjoint sets of original rungs involved. Indeed a tested path refers to at most two rungs, each carrying fewer than \(2D\) middle sites. Every retained path gives a new rung from P to Q.

* On one old rung use the two opposite exterior portions of that rung in its path order.
* On two different old rungs go to P along the first and Q along the second.

All new paths are disjoint, including their tips, and contain a nonbare slot. The extensions alone contribute at least \(2d\). Applying (1) to **these** rungs on exactly the same two rails gives
\[
                         t\le C_3D(1+M F(2d)).                 \tag{4}
\]
No rank ordering of the new endpoints is necessary.

Subdivide each nonbare slot once as a marking device only. By [Thomas and Yoo, Corollary 2.1](https://arxiv.org/pdf/2009.12230v2#page=3) as in [the first cut for long ears](all_long_ears.md#the-first-cut-leaving-a-bare-return-core), at most \(2t\) sites meet every such path. A deleted subdivision point can be replaced by either end of its edge. Let Z include \(Z_0\), these cut sites and the two marker ends, hence
\[
                         |Z|\le C_2 M+2kd+2t+2.                 \tag{5}
\]
The return core U on \(A-Z\) in the opening minus Z includes every remaining middle site, isolated ones included, and only bare edges. A used nonbare edge would occur between successive visits to different middle sites. This core is induced and each component incident with it after removal has just one joint in it, by [the return-core property](r2.md#the-return-core-and-a-separator-lemma). Here those components are in the logical graph with Z already removed.

Let \(\partial Z\) denote the set of distinct sites outside Z adjacent to it in the opening. A lost incidence at U either touches Z, or goes to one of these one-joint components. Every such component has to touch Z by 3-connectivity of the completion, because both marker ends were included in Z and both rails were deleted. The number of affected joints is at most \(|\partial Z|\) since different components are disjoint. Thus all but \(2|\partial Z|\) sites of U have their full logical star, entirely bare. The [embedded order bound](embedded_loss.md) on this actual bare subgraph, marking just the affected sites, gives an absolute constant \(C_4\) with
\[
            kD/2-2t-2\le |U|\le C_4(1+2|\partial Z|).          \tag{6}
\]
This includes the empty-core case. Three logical outside neighbors for an unmarked set follow from the original 3-connected skeleton since all its incidences remain. The order is strictly below N and there are no new physical comparisons on cut slot interiors.

At bounded logical degree use \(|\partial Z|\le\Delta |Z|\), first choosing \(\theta\) small enough relative to \(C_4,\Delta\) to absorb the \(2kd\) term. Thus
\[
                 k=O_\Delta(M/D+1+M F(D)).
\]
Here (4) is used after fixing \(\theta\). Since \(D\le M\), summing over the same floors as in (3) proves (2). The finitely many bottom scales use the rail length bound. At unrestricted degree, (4)–(6) still apply. In particular at a growing scale with \(k/(1+M F(D))\to\infty\) one can let \(\theta\downarrow0\) sufficiently slowly that \(t=o(kD)\) and \(|Z|=o(kD)\), while \(|\partial Z|=\Omega(kD)\). This is a distinct-neighbor requirement on a set of actual vertices. Its scale can be larger than M.

## 4. Consequences at a long circuit

For every fixed \(\delta>0\), any \(\delta M\) disjoint rungs on two disjoint paths at bounded logical degree have a subfamily of size at least \(\delta M/2\) with true maximum bounded by a constant depending only on \(\delta,\Delta\), for large M. At arbitrary degree this holds when all those rungs have nonbare support. The same two rails can be trimmed to a pair of disjoint subpaths with total bill \(O(M)\) at true maxima, retaining a positive proportion by the constant exception count.

In particular suppose a circuit of length at least \(cM\) occurs in this opening, at bounded degree. The [linear span argument](linear_rim_spans.md#4-a-fixed-pair-of-arcs-at-the-top) works unchanged with c fixed, by choosing its bin coefficient sufficiently small depending also on \(1+\log(1/c)\). Thus a pair of separated arcs of this circuit supports \(\Omega_{\Delta,c}(M)\) vertex-disjoint rungs of **uniformly bounded full true maximum**. They still have cyclic span \(\Omega_{\Delta,c}(M)\).

These claims are about prescribed prices and different choices in one family of graph tests. They do not say that all the rungs are usable on one cycle. [The tripod consequence](bounded_crossing_tripods.md) gives an additional uniform choice of supports in the bounded-degree application. [Finite controls](check_two_rail_tails.py) and [receipt](check_two_rail_tails.txt) test only the detour, ordering and arithmetic steps.
