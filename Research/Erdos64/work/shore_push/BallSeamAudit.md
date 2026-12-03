# Closed stars, local turns and seam lengths

Let G be a globally minimum-order simple dyadic-free graph of minimum degree at least three. Its square-freeness makes the graph on the neighbors of any v a matching with isolated vertices. An exterior site has at most one neighbor in N[v], since two would make a square. Contract N[v] to a hub. Each neighbor of v has an exterior incidence, so the hub degree is at least deg(v). The new graph is simple with minimum degree at least three.

A quotient dyadic cycle must use the hub. If its two feet coincide the cycle lifts at the same length, impossible. Thus it gives a physical cycle of length D+2 through v, for a dyadic D, meeting N[v] in just the two feet and v. The feet may themselves be adjacent. Their adjacency then also gives a physical D+1 cycle by shortcutting v.

For a set M of centers at pairwise distance at least four, the balls are disjoint and nonadjacent, and simultaneous contraction retains these graph properties. For any nonempty selected S, expand a quotient dyadic. At a used ball whose feet coincide, pass through that one foot; all other used balls are traversed through their centers. For the resulting simple cycle C,

    |C| = D + 2 |S ∩ V(C)|,       0 < 2 |S ∩ V(C)| < D.

The upper bound follows because a quotient cycle contains at most D/2 pairwise nonadjacent hubs and equality would give a physical 2D. Thus D is the unique power immediately below |C|. The affine hyperplanes 2Σ_(v∈M∩C) x_v=|C|−D cover the nonzero Boolean cube. The product of their normalized defining forms takes value one at zero and zero elsewhere; its unique multilinear representative has degree |M|. Hence there are at least |M| distinct genuine witness cycles. Restricting to every A⊆M proves Hall's condition, giving distinct witness cycles through each center, with the local three-site intersection. The representatives may correspond to simultaneous contractions.

## Closed subsets of a single star

For v fix any nonempty U⊆N(v) that is a union of components of G[N(v)]. Contract {v}∪U. The closure condition prevents a new parallel edge to a remaining neighbor of v. The hub retains each old incidence outside U at v, and every member of U supplies an exterior incidence. Expanding a quotient dyadic gives a D+1 or D+2 physical cycle through v. In the first case exactly one of its two cycle neighbors at v is in U, in the second both are in U. There is no further U site on this cycle.

On N(v) put every original adjacency, and join two sites whenever they are the neighbors of v on a cycle of length one more than a dyadic. For every connected component U of this auxiliary graph there is a physical D+2 cycle whose two neighbors of v are in U and whose remaining vertices avoid U. Indeed selecting that component rules out the D+1 alternative. In particular an isolated triangle-free neighbor is impossible. At a cubic triangle-free site at least two distinct turns occur among D+1 cycles, and a locally clean D+2 turn also occurs.

## Two physical seams

Suppose a proper two-edge cut joins shores P,Q at four distinct terminals, and, within each shore, the two terminals are nonadjacent. Denote their physical terminal-path spectra by S_P,S_Q. Each crossing cycle has length a+b+2 with a∈S_P, b∈S_Q.

Fuse both seam edges. At one specified terminal u, absorb all its same-shore neighbors into its own seam hub. All exterior sites have at most one edge to this enlarged hub: in u's shore this uses square-freeness, and in the opposite shore the hub contains only a single terminal. If there is an edge between the two seam hubs it comes from u's shore alone, and the other terminal there sees at most one absorbed neighbor. Each hub retains at least four boundary incidences counted with their endpoints, so the quotient remains simple of minimum degree at least three. A crossing dyadic now expands by two at the enlarged seam and one at the other. A noncrossing dyadic can lift with positive increment only in u's shore, using a two-edge turn through u with distinct same-shore feet. Therefore, for **each** of the four terminals u, either S_P+S_Q contains D+1 for some dyadic D, or there is an internal D′+2 cycle through u which meets its own closed neighborhood just in the two cycle neighbors and u.

If both within-shore terminal distances are at least four, independently choose any S of the four terminal fans and absorb them at the corresponding fused seam hub. The two enlarged clusters are disjoint and nonadjacent. A quotient dyadic that crosses gives a+b=D+|S|. A noncrossing witness lies in one shore after expansion, with length D+2k for k≥1 of that shore's selected terminal centers, each with the clean two-foot intersection. A visited fan can instead have coinciding feet and contribute zero. In particular a missing positive offset forces explicitly anchored internal near-dyadics. There is no assumption that a maximum terminal path has to supply the witness.
