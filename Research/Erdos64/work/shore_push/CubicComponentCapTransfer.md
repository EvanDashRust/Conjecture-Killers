# Keeping high-degree vertices at their genuine local degrees

Let G be finite, simple and dyadic-free with minimum degree at least three. Let U be its degree-three vertices, and H its higher-degree vertices. For a connected component C of G[U], let H_C be the distinct high vertices adjacent to C and let m_C(x) be the number of neighbors of x in C. Define K_C on C∪H_C by retaining all edges inside C and all edges from C to H_C, omitting any edges with both ends high. The map from K_C into G is **injective on vertices**. Each site of C retains degree three, and each x in H_C has exactly its physical degree m_C(x) in K_C.

Suppose every edge of G lies on a simple cycle of length at most six and distinct high vertices have distance at least four. Then every covering cycle uses at most one high vertex: any two of its vertices are joined by a circular arc of length at most three. Removing that high site, if present, leaves a connected path entirely in a single component of G[U]. Thus every edge of K_C keeps a full short covering cycle in K_C, and m_C(x) is at least two at every adjacent high x. This proof works with the weaker direct hypothesis that every edge of the cap has at least one short covering cycle visiting no high outside the cap and using no other cubic component.

If also m_C(x)≤3 for each incident x, then K_C is an actual short-covered subcubic subgraph. The [class-boundary theorem](ShortCycleCoverageBoundary.md) gives

    |C| + |H_C| ≤ C₆ · #{x in H_C : m_C(x)=2}.

In particular a single component with all multiplicities three yields an actual cubic short-covered graph and hence an actual dyadic in G. The same conclusion holds if H_C is empty. This exact local reduction does not delete length from cycles, add artificial edges or project a repeated high vertex. It can retain a vertex of arbitrarily large degree in G when its degree is three in this particular cap. Without the distance separation, short cycles which switch components have at least two distinct high sites, since switching back through the same vertex would violate simplicity. The argument need not preserve those cycles. A local multiplicity of four or greater likewise falls outside the subcubic theorem.

There is also a genuine-only minimality restriction in the unrestricted problem. In a globally least counterexample (minimize edges after vertices), H is independent: deleting a high–high edge preserves the minimum degree and order. If G[U] has at least two components, deleting any one C and all high sites thereby made isolated must leave some high site of degree one or two, or else the nonempty remainder would be a strictly smaller graph of minimum degree three. Thus for each such C there is x with

    1 ≤ deg_G(x)−m_C(x) ≤ 2.

For a degree≥5 high site this can occur for at most one component, and for a degree-four site for at most two (requiring an exact 2+2 split in the latter case). The structural bound above does not assume that every minimal counterexample has remotely separated highs or locally small multiplicities.

## Decay away from actual high or uncovered sites

Drop the separation, multiplicity and full-coverage hypotheses, retaining finite simplicity, minimum degree three, and absence of all dyadics. Put S equal to all sites of degree greater than three together with the endpoints of every edge on no cycle of length at most six. Let N_r count vertices at distance at least r from S, allowing infinite distance in components disjoint from it. For every r≥1,

    N_(r+3) ≤ C₆ (N_r−N_(r+3)).

Indeed the subgraph induced by the sites at distance at least r is subcubic. A site at distance at least r+3 from S has all three incident edges covered there by physical cycles of length at most six: each such cycle stays within three edges of that site. Hence these deep sites have degree three in the union of surviving short cycles, while every degree-two point of this union lies in the three-layer annulus. Apply the class-boundary bound to its components and sum. Iterating gives N_(1+3j)≤(C₆/(C₆+1))^j |V(G)|, independently of the maximum degree and the multiplicities of high-vertex attachments. The assertion controls the volume of a thick cubic short-covered region, without excluding a long individual path through one.
