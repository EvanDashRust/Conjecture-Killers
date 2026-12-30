# A growing circumference requires concentration of distinct neighbors

30 December 2026 UTC. Written extension of [the bounded logical degree ceiling](bounded_degree_ceiling.md). This removes a fixed maximum-degree requirement from the comparison. The scale used to measure concentration is **logical circumference**, even when the number of logical sites is much greater.

## 1. The statement

Use the same actual proper, enclosed or excess-bounded rigid openings as in [the bounded-degree statement](bounded_degree_ceiling.md#theorem). Fix \(c>0\) and require a logical circuit with at least \(cM\) steps. There is **no** sequence with \(M\to\infty\) satisfying the following condition in the opening:
\[
 \text{for every }\epsilon>0\text{ some fixed }B_\epsilon
 \text{ gives }\quad
       \sum_{v\in S}d(v)\le B_\epsilon |S|+\epsilon M
                    \quad\text{for every }S\text{ eventually}.       \tag{1}
\]
Only logical degrees in this particular opening occur. This is equivalent to
\[
                \lim_{T\to\infty}\limsup
                  \frac{1}{M}\sum_{d(v)>T}d(v)=0 .
\]
One direction uses the degrees above \(2B_\epsilon\), the other a direct split. There is no requirement of a summable tail. In particular the bounded-degree theorem extends to any fixed vanishing upper envelope for this tail, and to an \(o(M)\) total number of incidences beyond any one fixed degree threshold.

Equivalently, on any proposed growing sequence there must be a subsequence with a set of **\(o(M)\) vertices having \(\Omega(M)\) distinct outside neighbors**. To see this, when (1) fails choose thresholds tending to infinity and take vertices above them until reaching a fixed positive multiple of M in degree. At most one overshoot and hence only \(o(M)\) sites are needed. The induced graph on the set and its outside neighbors has fewer than twice its order in edges, since any logical subgraph of minimum degree three would give a forbidden physical subgraph by restoring all its slots. Thus the degree mass really does require that many distinct neighbors.

## 2. Geometric consequences of (1)

Assume a sequence satisfying (1) exists, and choose the same [maximum-score rim C](mixed_score_ladders.md#1-mixed-score-and-statement), of \(m=\Theta(M)\) sites. The proof of the ladder statement there made no degree restriction. In the following estimates it is equivalent to use m or M to define a negligible fraction. Thus:

* Every \(o(M)\) set has \(o(M)\) outside neighbors and hence a negligible neighborhood at every fixed radius, by iteration.
* More generally, for fixed radius r and a desired output tolerance, a sufficiently small input fraction of M suffices uniformly for a neighborhood that small. Otherwise some sequence of inputs of vanishing fraction would contradict the preceding property. Every set of order \(O(M)\) has a fixed-radius neighborhood of order \(O_r(M)\), using (1) at one fixed tolerance.
* At a uniform rim site, degrees throughout any fixed-radius ball are tight. The high-site sets have vanishing fraction as the cutoff increases, so their fixed-radius neighborhoods do too. This applies to the original graph before any edge deletions. Subsequential limits are locally finite. The line-site mass transport identity still follows from finite counting, first restricting both ends to bounded-size balls and then removing those bounds.

For every \(H\to\infty\) the maximum matching of C-ears with a nonbare slot and at least H logical edges is \(o(M)\). Indeed apply [the score cut](mixed_rim_localization.md#2-a-cut-for-cost-ladders-without-bounded-degree) at H. The resulting S has size \(o(M)\). Each surviving rung with so many logical steps gives a different off-rim component meeting S, by precisely [the middle test](mixed_rim_localization.md#3-long-rungs-at-bounded-logical-degree). No degree bound is needed there up to this point. There are at most \(|\partial S|=o(M)\) such components.

For all bare rungs of at least H steps apply [common-prefix activation](unequal_prefixes.md#2-a-finite-consequence-when-only-a-few-active-ears-survive) at \(h=\lfloor H/2\rfloor\). Its boundary bound by \(B(|S|+M)\) holds by (1) with \(\epsilon=1\). For a fixed sufficiently small \(\theta\), we just proved \(a(\lfloor\theta h\rfloor)=o(M)\). Thus all such bare rungs together number \(o(M)\). This use of a common prefix works even when \(a(d)/M\) has no summable decay over dyadic d.

Here is an independent shortcut if only remote returns are needed. Mark subdivision sites of all nonbare slots both of whose ends are at least h away from C. The preceding bound for adjustable paths and the [marked-path cut](https://arxiv.org/pdf/2009.12230v2#page=3) allow deletion of arbitrarily few sites relative to M by taking h sufficiently large but then fixed. Include the marker ends. The return core on surviving C sites uses no such remote edge. The core has an arbitrarily small damaged fraction on scale M by (1) and the one-joint charge in [logical localization](mixed_rim_localization.md). Mark also the sites within distance \(h+1\) of C in the original graph, of order \(O_h(M)\). On deleting the nonbare edges of the core these further marks cover all new incidence losses. [Bare loss](embedded_loss.md) now bounds total core order by \(O_h(M)\). For any matching of ears reaching distance R each survivor needs at least R distinct vertices there. The fraction lost to the cut was fixed before increasing R, as required.

## 3. Two colors and the price barrier

The linear logical tile inequality on C yields \(\Omega(M)\) disjoint crossings on two fixed separated arcs exactly as in [linear spans](linear_rim_spans.md#4-a-fixed-pair-of-arcs-at-the-top), with the following modification to the vertex hitting proof.
 Take the bin-length fraction small to control the length term in the tile inequality, leaving boundedly many bins. Choose \(\sigma>0\) so any cut of at most \(\sigma M\) sites together with its neighbors has size below the fixed tolerance that would contradict the tile inequality. This is possible by §2. Now delete end strips of sufficiently small fixed fractional length that together cost at most \(\sigma M/2\) sites. The additional hitting set of size at most twice the packing cannot fit into the other half of the budget. This proves the required packing and permits averaging over the boundedly many arc pairs.

Since every matching has a vanishing fraction of arbitrarily long rungs by §2, these two arcs have \(\Omega(M)\) disjoint crossings of bounded logical length. A bounded **price** cutoff on some positive fraction follows as well by [the nonbare price tail](two_rail_tails.md#1-statement), since the bare rungs are already short. Color the rim by these two arcs and at most two remaining intervals. On passage to a limit the event E of a component with multiple rim colors has positive probability.

The rest of [logical localization](mixed_rim_localization.md#4-localization-and-visible-paths) remains valid. The terminal transversal can be taken sufficiently small before charging its outside neighbors by (1). The region U stays in a fixed-radius neighborhood of C, now of order \(O_h(M)\) by §2. Boundary intensity tends to zero by the same truncated local test. Every fixed logical ball of the root eventually lies within U with probability tending to one, by the small-neighborhood estimate, and joint intensity tending to zero still implies vanishing visibility by first bounding the doubled ball size as in [line intensity](line_intensity.md#basic-rules). Thus every visible edge is still on a finite passage between line sites.

In [the price barrier](mixed_price_barrier.md), all claims hold on this same subsequence. The two-rail estimate is used only for paths containing a high slot. The monochrome ladder calculation needs bounded degrees only in these two places.

* A proposed positive fraction of bad sources for bounded-length links can be restricted to sources with balls of radius \(4(r+L+1)\) of fixed bounded order and still have positive fraction. This suffices for the conflict count when the source links have length at most r and the high rung paths at most L edges. All sources meeting a common site or a common such rung are in the indicated ball of any one of them.
* The neighborhoods of all discarded bounded rungs together are \(o(M)\) by §2.

Everything on the mixed event now has finite limiting price, and the outgoing true maximum on the rim has finite mean, with no moment on off-rim prices assumed.

## 4. Fragmentation and transfer with varying degrees

Use [the finite-component lifting proof](finite_component_lines.md). Its fixed-cap fragmentation coefficient on the number of marks is \(6A+1\), with A the absolute bare-loss constant. This is independent both of the true price cap and of the fixed degree bound used **inside the fragment**. Only the final bounded component order depends on either. This order of choices matters.

For each desired flag density b on the m scale, choose an initial rim block F by the [rim flags construction](rim_flags.md#a-finite-piece-on-the-scale-m). Its small terminal cut has as small an outside neighborhood as desired by §2 and the same is true of its total incident degrees. Thus we can prescribe an arbitrarily small fixed mark fraction **before** using the radius R. This gives \(O_R(m)\) sites in F with each site within R of a rim source in the original logical graph. Pay a sufficiently small additional mark fraction to cut off every site of original degree above a fixed sufficiently large bound, by (1), marking all surviving neighbors of deleted sites. Deleted sites can themselves be flagged.

For the next step the bounded degree of this fragment is not by itself a bound on the number of assigned sites within distance R in the **original** graph. To ensure this, also flag and remove all sites in F within \(4R+4\) original steps of a vertex above a further fixed degree bound. This costs arbitrarily little, including marking neighbors, by the neighborhood estimates in §2. It suffices to use one sufficiently high bound for both removals.

Assign a surviving vertex to a rim site within R of it, always itself at a rim site. At each such assigned root its original ball of radius \(2R+2\) now has bounded order. Thus the finite classifier argument of [conditional localization](finite_component_lines.md#3-localizing-on-the-invariant-event) works with bounded multiplicity on all assignments. In the disagreement estimate restrict to roots with this ball bound. The reverse count needed in transport is bounded too: all roots seeing an error site within \(2R+1\) under this restriction are within its ball in the original graph, with bounded branching along every path in the count. Equivalently count backwards from the error site along paths of at most \(2R+1\) edges having every site below the specified degree cutoff. Choose a fixed J and then the approximating cylinder accuracy so the remaining costs in marks are sufficiently small. The approximation tests still inspect original neighborhoods. Their extra degrees need only be locally finite in the limit.

As in that proof, mark also the sites losing incidences in the accepted region, and flag all the marks and the fixed-cap fragmentation deletions. The acceptance bit can be kept on **all** rim roots even if already flagged. The total flag bound is \(bm\) by using successively small fractions of \(b/(6A+2)\) on each mark cost and choosing fragmentation accuracy after the order bound for F. The two-level expectation and bounded clear-component tests use no fixed global degree. Visibility of a flag at a fixed radius tends to zero by §2, dividing by the fixed probability of E on conditioning. Thus the [ends and physical lifting argument](finite_component_lines.md#4-ends-clear-components-and-lifting) gives only one line on E. This is the contradiction.

## 5. Scope

The result asserts concentration at the scale of a long qualified opening. The high sites could be away from the maximizing rim. To use the conclusion in a descent one would need actual paths from a sufficiently large structure into such a set, or a way to exclude concentration throughout the opening. Mere counting of logical incidences does not supply private simultaneous transits or an unrestricted density comparison.

[Finite controls](check_unequal_prefixes.py) and [receipt](check_unequal_prefixes.txt) concern the new common-prefix routing. There is no new verification of a limit theorem by machine.
