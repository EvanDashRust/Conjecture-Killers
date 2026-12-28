# A terminal count at the Pass 404 interface

This corollary uses the **logical** atom and interval licenses of [Pass 404](https://github.com/EvanDashRust/Conjecture-Killers/blob/cfd3b02a9a174194598196c3176ac1fc23ff4b16/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-404.md) and the direct selected-edge case of [Astra's polynomial expansion theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/d65c30835b3a493399e7f88c6b4bc1e23ee806ed/Research/Erdos64/work/astra63/polynomial_active.md). The [density bound](Density.md) concerns a different minimum. There is no assumption here that a least failure of a weak interval license minimizes unrestricted counterexamples.

In an opened atom let $h$ count high anchors, $t$ the unpinned cubic anchors with exactly one high neighbor, and $b$ all other low anchors including the pins. Let $C_2$ be the absolute edge-to-vertex bound of the cited expansion theorem at radius two for direct selected crossings. Then
$$
                     t\le 5(C_2+2)h+3b .
$$
This is independent of all true price caps.

Take a maximal family of vertex-disjoint triples of consecutive exclusive terminals. For an entirely bare triple (including all three spokes), project the outer pair at length four. These paths have disjoint interiors and count at most $2h$ by Pass 404, Section 1.

On each other triple choose two adjacent terminals whose two spokes and joining edge contain an active slot. This is possible for every position of the active slot. The three-slot path has an interval $[L,U]$ with $U\ge2L-1$, since at most two slots are bare. Here $L\ge3$. A loop would give a dyadic. Two parallel paths would give one too, since their sum interval has upper endpoint at least twice its lower minus two. For integer $a\ge3$ the next power at or above $a$ is at most $2a-2$. The paths are private off the high labels, so these tests are on simple physical cycles. Their projection is simple.

In each such path select any active edge as crossing. Assign the parts before and after that edge to the respective endpoint labels. This gives disjoint trees about the labels of radius at most two even if an active spoke had to be chosen. Restrict to the union of these paths, a simple logical graph whose cycle sums avoid dyadics by the private slot model. The direct selected-edge theorem bounds these triples by $C_2 h$. This use requires no degree bound on the label vertices.

In the terminal graph, paths and cycles have maximum degree two. On a cycle with $m$ selected triples the remaining runs each have order at most two, so the cycle has order at most $5m$. Every cycle has a triple since the graph is simple. A path has order at most $5m+2$. Each path has exactly two low incidences to other low anchors, including for a singleton. These use at most $3b$ incidences in total. Summing proves the bound.

The remaining obstruction includes atoms with many unlabeled cubic anchors. The estimate supplies no lower bound on $t$ in that case.
