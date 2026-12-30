# Arbitrarily many high sites in the four-defect incidence controls

30 December 2026 UTC. A two-port concatenation of the [large-girth controls](four_loss_girth.md). No argument here transfers all-power avoidance past the specified cutoff.

**Result.** For every \(k\ge1\) and dyadic \(g\ge8\) there is a finite simple bipartite graph with two bivalents on each side, k independent degree-four sites on each side and all other sites cubic. All high sites are mutually nonadjacent, with disjoint neighborhoods. Its shortest cycle has length exactly g. In either orientation every nonempty selection using zero or two incidences at each middle has **at least two** branches used at degrees one or two. In particular the equalities and one-free tests can persist with arbitrarily many high sites.

There are two choices of matching the four bivalents into two new edges, one across the two colors and one within colors, such that for either choice the completed graph is 3-connected with girth at least g. The restored edges are disjoint, and both their pairs of ends have even total color sum taken together. This models the skeleton geometry of the exceptional parity case. The graph has an actual dyadic cycle of length g, so these are controls on the lower-scale and algebraic conditions only.

## 1. Responses at a pair of ports

For a four-defect graph put one external bit at each bivalent port. Count that bit along with all the selected incidences at its site, whether the site is a branch or a middle. A pair of ports will be called closed to a full selection if setting both of their external bits to one, the others zero, cannot give counts zero or two at all middles and zero or at least three at all branches. Require this separately for each orientation. Setting just one external bit to one is already impossible for a full selection in either orientation. At a branch, removing the bit leaves just that one branch low. At a middle the bit has exactly one internal mate, whose deletion leaves at most one branch low. In both cases at least two internal contacts had to be selected at the affected branch, so the resulting selection is nonempty.

In the eight-by-eight control and its amplified forms the two disjoint pairs
\[
                    L=(A_0,B_1),\qquad R=(A_1,B_0)
\]
are closed to a full selection. For the direct check use the four low labels from [the one-high proof](one_high_bare.md#1-quotient-and-simultaneous-controls). In the normalized basis of [the switch construction](four_loss_girth.md#1-label-criterion-with-one-high-vertex-on-each-side), the sum of each specified pair of low labels is good in all four trims, separately in both orientations. This is included in [the finite checker](check_four_loss_girth.py). At a bivalent branch the external bit one forces both internal contacts. At a bivalent middle it calls for odd internal parity, forcing one contact. Thus the sum of low labels is exactly the syndrome that the high branch must cancel to make a full selection. A good value requires it to use one or two incidences, impossible. The identity transformations in the large-girth construction preserve all the low labels.

## 2. Concatenation

Take k disjoint copies of the graph with the prescribed g. Join R of each copy to L of the next, by the two edges connecting opposite colors. Only L of the first copy and R of the last are left as bivalents.

In a nonempty selection in the combined graph, if no joining edge is used the two-loss requirement already follows in a single copy. Otherwise consider the first and last copies incident to selected joining edges. These are different copies. In each of them exactly one end pair can have nonzero external bits. Hence there must be a low branch there by §1, even counting the external bits. This gives at least two low branches in total. There is no assumption about exchanges between different copies at this step. Each part has \(k\) high sites and two bivalents and the parts are equal in size, so both weighted capacity equalities hold. The same selection test applies after arbitrary incidence deletions. If a branch family and disjoint middle family each mix the two colors, the chosen edges split by orientation, with disjoint branch families.

## 3. Connectivity and girth

For closure use either bijection between the two end pairs L and R. For \(k=1\) use [the original completion result](four_loss_girth.md). For \(k\ge2\), the inter-copy graph is a ring with doubled links, including four edges in the two-copy case.

Each copy without added edges remains connected after one site deletion. This holds in the original eight-by-eight graph by direct inspection or [the checker](check_four_loss_girth.py), and each switch preserves it by subdivision and addition of an edge. If at most one vertex per copy is lost in a deletion of at most two vertices, the contracted ring remains connected after at most two inter-copy edge losses. If both deletions are within one copy, the other copies form a connected set. Every remaining component of the affected copy contains a surviving port, since that copy completed on its own would be 3-connected and no component avoiding all ports could be connected to the others by such a completion. There are at least two surviving ports, and each is still attached externally. Thus the completed graph is 3-connected.

Any two distinct ports within a copy have internal distance at least \(g-1\). Indeed one of the three matching completions of that single copy joins them, and all three have the stated girth. Every cycle passing between copies contains an internal path between distinct ports and a joining edge. This proves the girth bound both with and without the final matching. The designated g-cycle retained inside each copy gives equality.
