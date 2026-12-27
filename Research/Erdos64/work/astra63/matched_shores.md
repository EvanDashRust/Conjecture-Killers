# A linear matching of full two-terminal regions

**Written implication.** Use [expansion away from a boundary](physical_gap_boundary.md). The first statement below is an alternative concerning a single finite graph with a local comparison. The application to the one-defect minimum additionally uses [embedded loss](embedded_loss.md). We do not obtain an evaluated order cutoff. We give the alternative first to keep it independent of whether that global minimum exists.

## A finite alternative with a free parameter

Let X be dyadic-free, finite simple, of order n. Let \(Z_0\) contain every site of degree below three and at least three sites in all. Require the exclusion (T) of the boundary theorem off \(Z_0\), for comparisons of order strictly less than n. A shore V is an inclusion-minimal nonempty set disjoint from \(Z_0\) with \(|\partial_X V|\le2\). Its closed support is \(V\cup\partial_X V\). We count disjointness **on the closed supports**, including both terminals even if their degrees in X are large.

Fix \(A\ge1\). Let t count any maximal family of shores with disjoint closed supports of order at most \(3A\), each closed support missing \(Z_0\). Then at least one of the following holds.

1. With \(C'=C_{1/(3A)}\) from the boundary theorem,
\[
                          n\le C'(|Z_0|+3At).
\]
2. X contains an induced region R and a set B of boundary sites in R such that
   * \(|R|>A(1+|B|)\),
   * each site of \(R-B\) has all its original incidences in R,
   * every nonempty \(U\subseteq R-B\) with at least three sites of R outside U has at least three different external neighbors in R.

The requirement on the closed support matters. A shore meeting \(Z_0\) at a terminal need not have its local comparisons available.

**Proof.** Call the union of \(Z_0\) with the chosen supports Z. Suppose item 2 is false. We show (G) in X off Z.

First consider a shore V with its whole closed support off \(Z_0\). It has exactly two neighbors. With none use V itself. With one retain it if it sees V twice or more and omit it otherwise. The resulting nonempty subgraph has total deficit at most one and order less than n, contrary to (T). V is connected by minimality and cannot be a singleton by degree. Write x,y for its two outside neighbors. Each has at least two incidences into V, since if x had a unique contact v then \(V-\{v\}\) would be a smaller set behind v and y. Neither has more than two, and xy cannot be an edge. Either case would leave at most one bivalent in the induced closed support of order less than n, contradicting (T).

Thus \(P=X[V\cup\{x,y\}]\) has bivalents x,y, all other sites of degree at least three, with every interior star intact. Completing xy gives a simple 3-connected graph. After deletion of at most two sites the surviving terminals are together if any survive. Any other component missing the terminals is a proper nonempty subset of V behind at most two sites in X, unless all V remain together. That exception cannot separate from a surviving terminal since each sees V. With both terminals deleted V itself is connected. The order is at least four. Also P itself is 2-connected. A cutvertex either separates off a component missing both terminal sites, or separates x from y. In the latter case the side containing x with x omitted is nonempty by its two incidences, and is a proper nonempty subset of V behind x and the cut. A cut at a terminal likewise leaves a component failing minimality. This proves the claims. Applying the failure of item 2 to \(R=P,\ B=\{x,y\}\) gives \(|P|\le3A\).

Now take nonempty U with \(U\cup\partial_X U\) missing Z. If a nonempty subset of U had at most two exterior neighbors in X, it would contain an original minimal shore with closed support inside \(U\cup\partial_X U\), contrary to maximality and the size bound. Thus all such subsets have at least three outside neighbors. Take \(R=X[U\cup\partial_X U]\), \(B=\partial_X U\). Every star in U is unchanged, so the failure of item 2 gives
\[
                 |U|\le A(1+|B|)\le 2A|B|.
\]
This proves (G) at \(1/(3A)\). Since (T) passes from off \(Z_0\) to off Z, the boundary theorem gives item 1.

In particular one can add further prescribed sites to the initial damage before taking the matching. The estimate is in terms of their **number**, even for high sites. A star of arbitrary multiplicity at one terminal contributes at most one element to a matching.

## At the actual one-defect comparison

Write N for the [one-defect minimum](terminal_comparison.md#exact-reduction). For any dyadic-free X of order at most N take A to be at least one and the constant in [embedded loss](embedded_loss.md). Then item 2 is excluded by exactly its vertex-boundary hypothesis on R, since \(|R|\le |X|\le N\). The comparison in (T) is automatic. In particular for a graph attaining N, take \(Z_0\) of order three including the possible bivalent. There are at least
\[
                           (N/C'-3)/(3A)
\]
mutually disjoint closed supports, each of order at most \(3A\). This is a linear lower bound above a fixed threshold. It indicates no positive number when \(N\le3C'\). There is no assumption that an embedded two-defect witness is itself a one-defect example.

There is a further useful conditional version. Include all vertices of degree above three in \(Z_0\) as well. At a minimum with k such vertices use \(k+3\) in place of the error term 3. Each matched piece is subcubic and each of its terminals has exactly **one** edge to the exterior. The matching is therefore of true two-edge shores, with all endpoints inside the pieces distinct. This last version is informative if k is small enough. The arbitrary-degree version has no k term and makes no single-edge assumption at a terminal.

The same proof applies for \(|X|\le M\le N\) with M the two-defect minimum. At order M itself there cannot be a proper physical two-defect support. This gives only an unevaluated bound there. For an unrestricted order minimum m the premises \(|X|\le N\) and (T) on the whole graph are not automatic. The [separate physical core packing](physical_core_packing.md) includes its own argument for m.

The result about N alone would admit a vacuous constant if N were finite. The graph-level alternative and the boundary theorem have independent hypotheses. The embedded input is the one restricted to orders at most N. **No inference that this rules out a single finite N is licensed.**

## Exact physical prices at a matching

For X attaining N, all matched poles P miss at least three other sites. Each supplies a terminal length in each of
\[
       \{2\}\cup\mathcal D,\qquad \mathcal D-1,\qquad \mathcal D-2,
              \qquad \mathcal D=\{4,8,16,\ldots\}.
\]
For the first use a common neighbor or identify the nonadjacent terminals. For the second add the missing edge. For the third add a fresh bivalent joined to the two terminals. All comparisons are simple, have at most one bivalent and have order below N, and in each case the old graph had no dyadic. The powers need not be equal, and the last assertion cannot be made in this way for the entire graph obtained by removing just q from the N minimum. A crossing cycle between P and its actual exterior must use one simple x,y passage on each side. Its exterior price therefore cannot be any of 0, 1, 2 when that would produce a genuine crossing. In particular there is no external common neighbor of x and y.

The first two comparisons give both parities, so [the unit change lemma](unit_passage.md) on the simple 3-connected completion supplies two consecutive terminal lengths. Independently [the computer-assisted third margin](third_margin.md) gives \(b_i\ge2d_i+3\) for the extremes of the terminal lengths of \(P_i\). This last input is unnecessary for the matching theorem.

Form the exterior graph by removing all open interiors of the matching and adding one marked edge per pair of poles. It is simple by nonadjacency and disjointness. For every simple cycle using k marked edges and t ordinary edges, the true crossing lengths are
\[
                             t+\sum_{i=1}^k L_i,
\]
where \(L_i\) are the respective simple terminal length sets. Every choice gives one physical simple cycle by disjointness. All these lengths miss dyadics. The marked edges are a matching, so \(t\ge k\) when \(k\ge1\).

In fact \(t\ge k+2\). If \(t=k\) or \(k+1\) and \(k\ge2\), arrange disjoint copies of just these k poles in a ring using ordinary edges for the joins, with a single two-edge join in place of one ordinary join if \(t=k+1\). All original sites have degree at least three and at most one new bivalent is used. This graph is simple also at two pieces since the two joins have different ends. It omits at least the three protected sites before the possible one-site addition. Every cycle using different pieces goes once around the ring and has exactly an old length by the sum formula. Internal cycles were already allowed. This contradicts N. For \(k=1\) use the individual comparisons. In ordinary terms every such cycle passes at least two vertices **in addition to** the \(2k\) matched terminals it uses in its marked edges.

For large k the separate margin input gives a stronger inequality \(t>3k-O_A(1)\). To see this, let \(H=\lceil3A\rceil\). Choose a consecutive pair in each \(L_i\). In the sum of any H of these menus the chosen pairs alone furnish an interval of width H. Adding any other menu fills every integer between the new extremes of this interval plus that menu, since its largest gap is at most H. Iterating gives an interval in the total sum missing at most \(H^2\) at each end, for \(k\ge H\). When
\[
                       t\le3k-3H^2,
\]
its upper end is at least twice its lower end, using \(b_i\ge 2d_i+3\). It contains a power and the sum formula gives a real dyadic. This is impossible. Thus any proposed universal closure by this route must handle cycles on which the ordinary portions are sufficiently long, or find another incompatible set of crossings. The matching is simultaneous, but its density in each individual cycle has not been proved.
