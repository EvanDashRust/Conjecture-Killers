# All weak slots have local returns at typical sites

Use [the polynomial projection theorem](polynomial_active.md). In the setting of [the incidence groups](activation_groups.md), drop the hypothesis \(W/J\to\infty\), taking all nonbare edges as selected. Thus every logical edge is bare of price one or offers an interval \([l,u]\) with \(u\ge2l+1\), all prices positive integers. Keep the independent circuit test and the degree and marked-neighbor assumptions. We prove exactly (2) of the group lemma, for every fixed s.

## The extra compression

Follow the proof of that lemma up to the simple high-girth projection obtained with \(m\ge\alpha n\) designated edges, \(q\le4m/5\) sites and girth above g. None of that part used prices. In particular the witnesses of those crossing edges are pairwise disjoint. Its branch sets have radius at most \(2R\) with R fixed before g. We can prescribe g arbitrarily large by fixing the final incidence test t after R. The new difficulty is the dependence of the projection bound on the shallow radius.

Take an integer \(a=16\). In this high-girth graph repeatedly do the following operations as available.

* Delete an isolated site or leaf.
* Delete an entire component that is a cycle.
* Delete the interiors of a maximal chain of consecutive bivalent sites if it has at least a internal sites. More explicitly trace from a vertex of degree at least three through degree-two sites until reaching a different degree or returning to the start. Delete all the bivalent sites of this chain. The ends need not be different.

Use the first operation before the third. Thus in the remaining graph all vertices are on chains with two ends of degree at least three, or have degree at least three themselves. Each chain deletion loses one unit of edge surplus (edges minus vertices), and costs at least a sites. The other operations do not decrease the surplus. It follows that at least \(m/5-q/a>0\) surplus remains.

Suppress all the remaining maximal degree-two chains. Each resulting edge accounts for at most a old edges. This gives a multigraph of minimum degree at least three and girth greater than \(g/a\), counting loops and parallel pairs in the test. Let v be its order.

For a positive integer h choose \(g>a(8h+2)\). Then the graph is simple, and every ball of radius h contains at least \(2^h\) sites by minimum degree and girth. Use closest-center parts about a maximal set at mutual distance greater than \(2h\), as in the original proof. Each part contains such a ball and has internal radius at most \(2h\). Each induces a tree, and there is at most one edge between two different parts, again by girth. On contracting the parts we obtain a simple graph with at most \(v/2^h\) sites and at least \(v/2\) edges by preservation of the surplus.

This graph is a projection of the required kind in G. In lifting the suppressed chains, give the open interior of each chain to one endpoint. A tree of radius \(2h\) thus lifts to a connected set of radius at most \(a(2h+1)\) in the first projection. Its lift through the original parts has radius at most
\[
                          r=2R+(4R+1)a(2h+1).
\]
Every crossing still uses an original designated active edge. The witnesses remain disjoint. But the edge density at least \(2^{h-1}\) contradicts (1) of [polynomial expansion](polynomial_active.md) with \(A=1\), by choosing h sufficiently large in terms of the already fixed R and s, and **then** choosing g and t. This proves the claim.

## Consequences for sparse damage

As in [activation density](activation_density.md#use-the-bounded-prices-only-after-fixing-a-moving-cutoff), pass to a subsequence with limiting counts for the nested active sets. The estimates just proved give
\[
 \lim_{s\to\infty}\limsup_i
 \frac{\#\{\text{sites incident to both }U_s\text{ and an edge outside }U_s\}}{n_i}=0 .
\]
Only the incidence groups and uniform degree integrability are used for this implication. No passage prices or widths need to be truncated.

Now impose the [embedded loss](embedded_loss.md) input on the bare subgraph with its own sites and allowed order. For example, assume the original logical graphs have order at most N. This step uses the earlier written theorem with its separate dependencies. Consider the graph of edges outside \(U_s\) on their endpoints. Every such edge is bare. Mark the previous marks and the mixed sites in the display. Every unmarked vertex in this graph retains its entire original star, so the three-neighbor test still holds. The embedded estimate bounds its order by a constant times one plus the number of its marks. Thus, in the same successive limits, a vanishing fraction of sites meet an edge outside \(U_s\). Isolated sites are already marked. Uniform integrability also makes the fraction of edges outside \(U_s\), relative to the order, vanish.

Two further consequences follow.

1. Root at a uniform logical site and take any locally finite subsequential limit along a sequence with the given hypotheses. Almost surely at every vertex of the rooted component all incident edges lie in one group generated by finite simple cycles. Indeed for each tolerance first choose s with the preceding conclusion and then use (2) of the group lemma at sufficiently large t. Each is a fixed local test at the root. The same applies at any fixed distance by the small-neighborhood estimate from uniform integrability. Passing through countably many integer distances gives the result. The limiting component has minimum degree at least three and no articulation, since any two neighbors of a site can be joined avoiding that site, using the chain of cycles in its incidence group. It is infinite, since each finite component of the original graphs must contain a mark by the padded neighbor test. One can also take the local limit before using the embedded theorem if one keeps the possibility of a completely bare component.

2. The logical graphs can be broken into bounded components by deleting arbitrarily small fractions of edges relative to n. For a given tolerance first choose s so the omitted inactive edges use less than a third of the budget. Then choose a finite D so that active edges whose chosen witnesses meet a vertex of original degree above D use less than another third. Indeed their endpoints are within fixed distance s of such vertices. The fixed-radius uniform integrability argument in [the group proof](activation_groups.md) applies. The surviving active graph has degree at most D, and its subgraphs have the uniform polynomial shallow density bound (1) of [polynomial expansion](polynomial_active.md). Witnesses may be taken in the original graph since they are used only in the contradiction there.

   By the separator theorem cited in that proof there are \(c,\delta>0\) at these fixed parameters such that a graph on q remaining sites has a balanced separator of size at most \(cq^{1-\delta}\), with each remaining component of size at most \(2q/3\). Recursively remove all edges incident to these separators until each component has at most b sites. To count the cost, at each step charge at most \(Dc q^{-\delta}\) per site of its part. The geometric series looking backwards from the last cut bounds the total charge per original vertex by \(Dc b^{-\delta}/(1-(2/3)^\delta)\). Choose b large enough for the last third of the budget. The same conclusion holds without taking a subsequence, since failure would persist on a subsequence with converging active counts.

These conclusions concern the logical graphs. A typical vertex in an arbitrarily large private slot need not have the same limiting law as a logical root. In particular the result has not ruled out a one-ended infinite block and gives no uniform finite exclusion by itself.
