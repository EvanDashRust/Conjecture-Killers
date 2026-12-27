# Simultaneous reduction of the entire minimal-shore forest to ordinary links

**Finite comparison at N.** Assume a dyadic-free minimum H as in [the one-defect comparison](terminal_comparison.md#exact-reduction), with the same tie-breaks. Take any nonempty family of the minimal two-neighbor shores of [embedded loss](embedded_loss.md#a-finite-localization-of-the-missing-case), with the prescribed marking there. Use all of them if desired. This result does not require the extra degree tie-break in [the structural reduction](shore_forest.md).

There are two outcomes.

1. A two-terminal piece consisting of **all of \(H-q\)** is assembled from the given shores by the series and parallel operations below. Here q is the bivalent site, and this is a specific recursive description of its two-terminal exterior. The last operation and the terminal prices are given below.
2. The entire family is absorbed into disjoint link interiors. Replacing **any nonempty subset** of the resulting links by individual ordinary edges gives a strictly smaller **simple one-defect graph**. All these graphs have actual cycles of power length. Their cycles have an exact description by sums of independent prices in the same smaller graph. In particular, the reduction does not assert that an ordinary-edge cycle necessarily lifts at its unmodified length.

This covers components with cubic poles as well as components joined at high sites. The reduction uses actual exterior edges whenever needed. It has no requirement about the absolute order of a core. If H has no defect, it is 3-connected by [serial reassembly](serial_reassembly.md#the-branch-without-a-bivalent-vertex) and there is no initial shore with at least three outside sites. We therefore have q. Every neighbor of q is cubic and high sites, of degree at least four, are independent.

For a complementary decomposition of each whole two-terminal piece, including the \(H-q\) case, see [the rigid connector budget](rigid_connector_budget.md). It tracks identifications inside series strings even when both outside ends have unit leads.

## Pieces and a short physical exclusion

Maintain a family of connected pieces \(F_i\), each with two distinct terminals of degree two inside the piece and all other sites of degree at least three there. Every interior site has its whole H star inside that piece. A piece omits q. Interior sites are private. Pieces share no edges and can intersect only at common terminals. Edges outside the family are called ordinary. A piece is a subgraph, with no requirement that an extra edge between its terminals be included.

The initial closed shores have these properties by the two-contact and disjointness tests. In particular q cannot be a pole. Both its incidences would be into the open shore, leaving the other pole a cutvertex because of the third outside site. The two terminals of a piece cannot occur together as those of another piece. Their union would be a smaller physical subgraph of minimum degree at least three omitting q. All pieces have nonempty interior.

Write L for the actual terminal-path lengths of a current piece F. If F omits at least two sites of H then
\[
                      (L+2)\cap\mathcal D\ne\varnothing ,
                      \qquad\mathcal D=\{4,8,16,\ldots\}.       \tag{1}
\]
Add one fresh bivalent site at the two terminals. They become cubic, the order stays below N, and a dyadic cycle must use the two new edges. Thus **no external two-edge path** can join those terminals, since the true exterior return would close this same path to a dyadic in H. A physical extra direct edge between terminals is impossible at any stage, since F with the edge would have minimum degree at least three and omit q.

If F omits only q, its terminals must be exactly the neighbors of q. All interior stars are full and there is no possible extra direct edge. The piece is \(H-q\), giving the first outcome. Test for this at every stage. In all remaining steps (1) applies.

## Series operations

Whenever two pieces share a terminal of H degree four, unite them there. The shared site has no remaining incidence, so becomes an interior site of degree four. The two other terminals are distinct. For terminal menus \(L_1,L_2\) the new menu is \(L_1+L_2\).

Whenever two terminals of H degree three in different pieces are linked by an ordinary edge, unite the pieces using this edge. Each such terminal had just one unused incidence, so the two sites become full interior sites. The other two terminals must be distinct. If equal, the two pieces together with that edge would have minimum degree at least three and omit q. The new menu is \(L_1+1+L_2\).

These operations preserve the family conditions. A former cubic terminal used in an operation could not already be shared, and the degree-four site in the first operation served just the two indicated pieces. Repeat as long as possible. In particular every shared terminal now has H degree at least five.

## Temporary endpoints

For each end a of F, if a is high keep a as a temporary endpoint. Otherwise a is cubic and has exactly one ordinary edge \(au\). Use u as the temporary endpoint in place of a, including \(au\) in the tentative link. The site u cannot be an interior of a piece by fullness. It cannot be a cubic terminal of a different piece after the series steps. It may be a high terminal or an ordinary site, including q. An ordinary edge used as an extension in this step is used only once. The only way to use one twice would be a series step, or an extra edge between the two terminals of the same piece.

The two temporary endpoints must differ. If both moved to one site, the two ordinary edges make the external two-edge return excluded by (1). If just one moved to the other end, there would be an extra edge between the terminals. The tentative link has price set
\[
                              L+\sigma,\qquad
       \sigma=\text{number of cubic terminals of F}.
\]
Its internal sites are private and have all H incidences in the link. Its incidence count at an endpoint is one after an extension and two at a retained high terminal. Different tentative links intersect only at their temporary endpoints.

A temporary link whose two ends each use one incidence cannot have q as an endpoint if its other endpoint is joined to q by a remaining ordinary edge. Indeed q then uses its two incidences on the link and on that edge. The far endpoint would be a cutvertex unless the whole graph consisted of this link and edge. In that case the far endpoint also has degree two, impossible.

## Eliminating duplicates, including those created at high terminals

Use the following operations when there is a duplicate among the proposed ordinary links and the remaining ordinary edges. Recompute all series steps and temporary endpoints after each operation. The remaining ordinary edges in this paragraph exclude the extension edges.

**A link parallel to a remaining ordinary edge.** The link must have used two extensions. With none, two high sites would be adjacent. With exactly one the extension and the parallel edge give the forbidden two-edge return of (1). With two extensions denote the endpoints by u,v. Neither is q by the cutvertex observation. Take the link with the actual edge uv as a new piece with terminals u,v. These have degree two in the piece, and all interior stars are full. Its price set is
\[
                            \{1\}\cup(L+2).
\]
If the temporary endpoints are terminals of other pieces they are high and their old incidences in those other pieces are retained. The parallel edge was ordinary and disjoint from every extension, so all family conditions persist.

**Two parallel temporary links.** Their union has full interiors and degree at least two at both common endpoints. If at least one link uses two incidences at either endpoint, the union has at most one bivalent. It must therefore exhaust H. This cannot happen if q is absent. If q is present, it is one endpoint and each link uses one incidence there. At the other endpoint the union must have degree at least three. If only one link uses two incidences there, the union degree is three while the endpoint was a high terminal in H. If both use two, the union degree is four, whereas a shared terminal has H degree at least five after the series steps. Neither possibility exhausts H.

Thus both links use one incidence at each of the two common endpoints u,v. Neither endpoint can be q. Otherwise q is saturated, and v or u at the opposite end separates this union from every remaining site. If there is no remaining site the opposite end too is bivalent. There is no further edge at q. Both alternatives are impossible. Now make the union into one piece with terminals u,v. It has price set
\[
                            (L_1+2)\cup(L_2+2).
\]
Its internal stars are full. Each of these two parallel operations takes only currently ordinary edges and the indicated pieces. Even if an additional label u or v occurs on other tentative links, its other incidences remain exterior to the new piece.

Every operation either increases the number of physical edges contained in pieces, or keeps that number fixed while reducing the number of pieces. Both quantities are finite, and any increase is by at least one edge of H. This proves termination. The price expressions are exact. A series transit uses each part once, and a parallel transit must take just one whole branch. These rules describe terminal paths. A cycle wholly inside a piece is already controlled by physical dyadic avoidance.

## The reduced graph and all of its cycles

At termination without the first outcome let G consist of the remaining ordinary graph and one unit replacement edge per final tentative link. Remove all the link interiors. This is simple by the distinctness and duplicate tests, and q is retained. A moved endpoint uses just one incidence in the old link and gets one back. A high site of degree d which is a terminal in t final pieces has degree \(d-t\) in G, independently of the number of extensions arriving there. If \(d=4\), then \(t\le1\) after all series steps. If \(d\ge5\), then \(2t\le d\) gives \(d-t\ge3\). Hence q alone is bivalent.

For a nonempty subset S of these labeled edges let \(G_S\) keep only the unit versions in S and restore the exact tentative links on all other labeled edges. The degrees in G can only increase at retained sites. The restored interiors are full and do not coincide with any other site. No edge is duplicated. Every tentative link has a nonempty interior, so \(|G_S|<N\). Accordingly every \(G_S\) contains a dyadic.

Here is the exact price condition, on **one common graph G**. Put \(A_e=L_e+\sigma_e\) for each link e. For every nonempty S, there is a simple cycle C of G with
\[
        \left(
          |E(C)|+
          \sum_{\substack{e\in C\ \mathrm{labeled}\\ e\notin S}} (A_e-1)
        \right)\cap\mathcal D\ne\varnothing .                       \tag{2}
\]
For **every** simple C of G, however,
\[
        \left(
          |E(C)|+
          \sum_{e\in C\ \mathrm{labeled}} (A_e-1)
        \right)\cap\mathcal D=\varnothing .                          \tag{3}
\]
The sums are independent choices of one length per indicated link. In particular every witness of (2) meets S.

To justify both assertions, a simple cycle in any partial restoration either is confined to one link or traverses each used link by a single path between distinct endpoints. A second passage or a return to the same endpoint would repeat a site unless the cycle were internal. Contract the actual transit to the corresponding edge. The remaining cyclic sequence is simple and has at least three vertices, by absence of loops and parallel edges in G. Conversely any such C and any choices of the true transits concatenate to a simple cycle because the interiors are pairwise disjoint and disjoint from the rest of G. This accounts for **all** cycles. No internal cycle is dyadic, and G with all pieces restored is the original H.

Every \(A_e\) contains a power of two, allowing two. At \(\sigma=2\) this follows from (1). At \(\sigma=1\) use an existing terminal edge, or add it to the piece and force a path of length \(D-1\). At \(\sigma=0\), take a two-edge path if the terminals have a common neighbor, and otherwise identify the two nonadjacent terminals. They are high in H so nonadjacent. The smaller comparison has no deficit, and a forced cycle must open between the two preimages. These statements are independent across the links. They do not align the exponents of separate offers.

## The exhausted case

If the process stops with a piece on \(H-q\), there are no other pieces. If it was not already one initial shore, take the last operation that produced it.

* A series step gives a genuine block chain. The one-identification restriction and all the smaller total shifts in [serial reassembly](serial_reassembly.md#the-block-chain-at-a-bivalent-vertex) apply.
* Absorbing a direct edge gives two adjacent neighbors of q, with the exterior of that triangle the preceding piece. The [terminal triangle analysis](serial_reassembly.md#when-the-defect-itself-lies-on-a-triangle) applies.
* Absorbing two parallel links gives two cubic neighbors of q with the rest of \(H-q\) split into their two disjoint two-terminal branches. The [disconnected exterior comparison](terminal_comparison.md#disconnected-exterior) applies.

In particular the only unsplit exhausted case is the original single piece at the terminal path target. Otherwise the reduction either enters one of these series or parallel settings or gives the strict simultaneous comparisons (2). Neither (2) nor (3) gives the missing physical length without an additional price argument. This is a finite reduction and not an exclusion of all possible G.
