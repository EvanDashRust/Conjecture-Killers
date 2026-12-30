# Crossings with extra contacts on the starting rail

30 December 2026 UTC. A written extension of [the two-rail estimate](two_rail_tails.md). In particular this gives the finite-price event for [conditional line transfer](finite_component_lines.md) whenever two differently colored lines meet in the logical limiting component. The proof allows arbitrarily many limiting lines and does not need 2-connectivity of that component in advance.

## 1. A finite count

Use a proper rigid opening below the one-defect minimum N, also allowing the enclosed or bounded-excess roots of [clipped routes](clipped_routes.md#1-scope). Write M for the scale there, so for absolute \(J,C\) every simple logical path has
\[
                \sum_{e\text{ outside at most }J\text{ slots}} p_e\le CM,       \tag{1}
\]
with true independent slot maxima \(p_e\). Keep the [full slot estimates](rigid_width_exit.md#2-a-bounded-number-of-real-splits). On every nonbare edge the true menu has a unit step, cardinality minus one at least \(\delta p_e\), and minimum \(d_e\) with
\[
                           p_e-2d_e\ge\gamma p_e                 \tag{2}
\]
for fixed positive absolute constants. All slot choices lift independently on one simple logical circuit.

Take two vertex-disjoint simple logical paths A,B, possibly subpaths of one rim, and any vertex-disjoint family \(R_i\) of simple paths of at most h logical edges for fixed h. Each starts at a distinct \(v_i\in A\), ends at a distinct \(b_i\in B\), and otherwise avoids B. It can visit A **again**, with no restriction on the number, order or closeness of these extra visits. Let \(E_i\) be its initial segment from \(v_i\) to the first further visit to A or the final visit to B, whichever is earlier. Use true total maxima \(p(R_i),p(E_i)\).

For \(D\ge1\), \(c\ge1\), the following bound holds:
\[
 \#\{i:p(E_i)\ge D,\ p(R_i)\le cD\}
                           = O_{h,c}(1+M/D).                     \tag{3}
\]
In addition \(\#\{i:p(E_i)\ge M\}=O_h(1)\), with no cap on the rest of the path. Thus the count for \(p(E_i)\ge H\) and \(p(R_i)\le c p(E_i)\) is \(O_{h,c}(1+M/H)\) by dyadic summation. In particular, a uniformly bounded continuation after an initial segment of diverging maximum is harmless.

### A path between two B ends

Record the contacts of each path in order from \(v_i\) to \(b_i\). Pass to one of a bounded number of classes so their A contact counts and relative orders along A are the same. For any pair \(i,j\), form on A the closed intervals between their corresponding contacts. Let K be the connected component of the union of these intervals containing \([v_i,v_j]\), in ordinary real coordinates on A, restricting back to the sites and edges there. Thus K is **one** interval. Each corresponding role has both contacts in K or neither.

There is a simple \(b_i,b_j\) path in \(R_i\cup R_j\cup K\) containing all of \(E_i\) or all of \(E_j\). More generally any A interval K containing the two starts and having the paired membership property will do.

Indeed let \(t_i,t_j\) be the first hits of K coming from the B ends. Their roles are identical. If \(t_i=v_i\), use both initial approaches from B and the K interval between their hits. Otherwise reverse A if necessary so that \(t_i>v_i,\ t_j>v_j\) and exchange the indices so that \(v_i<v_j\). In the union, the site \(v_j\) is on the core of simple paths between \(b_i,b_j\). To check this, a site off that core would be separated from both ends by a single joint different from itself, by the [return core property](r2.md#the-return-core-and-a-separator-lemma). Such a joint must be on \(R_j\) and would miss \(R_i\). To separate \(v_j\) from the approach along \(R_i\) then K it must be in \([v_i,v_j)\). But the approach along \(R_j\) to \(t_j\) and K back to \(v_j\) misses this interval. This is a contradiction.

Every edge of \(R_j\) between \(b_j\) and the core site \(v_j\) also belongs to the core. The core is induced, and leaving it and returning through a single joint is impossible on a simple path. Thus a through path uses the first edge of \(E_j\) at \(v_j\). Its internal sites before the next contact have degree two in this union, so the full \(E_j\) is used. This argument allows an E with a single edge. It does not require the winning path to include the other E.

### Pair separation with conflicts

To each unordered pair assign the preceding K on A and \([b_i,b_j]\) on B. In a family of such objects with disjoint intervals on **both** rails, choose paths just proved. To use them together, draw an arrow from a pair to any other pair whose K meets one of the first pair's two paths \(R_i,R_j\). Outdegree is at most \(2(h+1)\), since each A contact lies in at most one of the disjoint intervals. The underlying graph has bounded degeneracy. Therefore at a loss of a factor depending only on h one retains a family with no conflicts.

Replace each retained B interval along B by the chosen path through its own K. These substitutions are simultaneous on a single simple logical path. The K intervals are disjoint, the original \(R_i\)'s are disjoint, the thinning removed cross-intersections, and no other B visit occurs. Each replacement contains a separate E with maximum at least D. Bound (1) gives \(O_h(1+M/D)\) original objects.

By the [two-interval transversal](arbitrary_ladder_matching.md#a-geometric-cutting-calculation) we may thus cut A and B at \(O_h(1+M/D)\) sites meeting every pair object. Drop every path hitting these sites at any contact, costing at most their number by disjointness. Further split the resulting subpaths at the J exceptional edges per rail of (1), and into consecutive bins of true total maximum at most \(\epsilon D\), for fixed \(\epsilon>0\) to be chosen below. As in [the earlier split](two_rail_tails.md#2-cut-at-every-scale-before-projecting), greedy subdivision costs \(O_{\epsilon}(1+M/D)\) bins. An oversized edge is simply not used in a bin. Allow singleton bins.

For a given pair of bins containing \(v_i,b_i\), classify every A contact of the record as left of, inside or right of its own A bin. Two records with the same pattern and same bin pair cannot survive. Indeed the intervals of corresponding contacts outside the A bin stay entirely on one side each. The component K used for that pair lies wholly inside the bin, and the B interval also misses the cut. This proves bounded multiplicity \(3^{h+1}\) per bin pair. Already for \(D=M\) there are only boundedly many bins, proving the uncapped assertion.

### A simple projection suffices

For (3) take one representative per occupied bin pair, and retain a fixed contact membership pattern. Choose A bins independently with probability one half. Retain a record if its own A bin is chosen and all **other** A bins hit by it are unchosen. This costs a factor at most \(2^{h+1}\) in expectation. In a realization retaining at least the expectation, the resulting simple bipartite graph has the occupied bins as vertices and the retained records as edges.

Let a simple projected cycle visit k bins of each kind. At each A bin combine the two incident records by the path test, taking the **whole** A bin as K. Only inside versus outside membership is needed here. Each resulting path between B sites uses a segment E of maximum at least D. Distinct such paths are disjoint, because the original records are disjoint and their other A visits miss all chosen bins. They meet the B bins only at their ends. The turns in the distinct B bins now give one simple logical circuit.

Its slot maxima are at most \(\max(c,1)D\). The number of bare edges is at most \(k(2\epsilon D+2h)\), counting the two original paths per A turn and all rail edges used within bins. For the nonbare edges, the sum W of their maxima is at least \(k(D-h)\) from the distinct E segments. Choose \(0<\epsilon<\gamma/16\), and take D larger than a constant depending on h and \(\gamma\). By (2) the upper endpoint minus twice the lower endpoint of the full hull of prices of the circuit is at least
\[
               \gamma W-k(2\epsilon D+2h)\ \ge\ \gamma kD/2 .
\]
The [uneven sumset estimate](uneven_sumsets.md#an-uneven-sumset-test), exactly as in [clipped routes](clipped_routes.md#2-simultaneous-independent-pieces), fills this hull with loss \(O_{\delta,c}(D)\) from each end whenever k is larger than a constant depending on \(\delta,c\). Indeed the excess cardinalities sum to at least \(\delta W\), all diameters sum to at most W and each term has a unit step. The bare cost is a translation. For k larger still the resulting interval contains a dyadic, impossible. The cycle is genuinely physical, and the only substitutions here are independent slot passages on it.

Thus the simple projection has bounded circumference. Each nonempty subgraph consequently has a vertex of bounded degree by the neighbors of a longest-path end. This proves (3) by the bin count. For bounded D use simply the logical rail length bound from (1) and distinct tips. This argument never needs a projection cycle visiting one bin twice.

## 2. Application to a colored line law

Take the hypotheses and root convention of [conditional line transfer](finite_component_lines.md#1-statement) on the same proper or enclosed openings, with \(m_i=\Omega(M_i)\). In addition split the oriented rim into a **fixed finite number** of consecutive vertex intervals and color each interval by a different color. All these intervals can include edges between their own consecutive vertices. Almost surely every visible line is monochromatic, since only boundedly many boundaries need be missed in each fixed-radius ball.

We claim that on the invariant event of at least two colors in the visible lines, every slot is almost surely of finite maximum. Therefore by conditional line transfer that event has probability zero. The finite mean premise there follows directly from (1) on the rim opened at one edge, counting that edge as one further exception. No control of total order in a large-price slot is needed.

### No invisible hanging pieces

First work in the original logical law, without requiring finite prices or a bound on the number of ends. Let T be the through core of the visible line sites, the union of all finite simple paths joining distinct such sites. It contains the lines. It is connected and induced, and components off it each have only one joint in T. These are the ordinary finite core facts: any finite contrary extra edge or connecting path together with fixed finite witnesses for its two core ends would already fail the finite test on a finite subgraph. One can take as terminals there all the line sites of that finite subgraph. A hanging component must be infinite by the finite-set neighbor condition.

For each arbitrarily small \(\eta\) use the region F and its marks **before fragmentation** in [§3 of the conditional transfer](finite_component_lines.md#3-localizing-on-the-invariant-event). Keep membership and marks as decorations in a joint limit. All line sites are in F. All sites of F are within some fixed R of the union of the lines in the original logical metric. All edges missing from F have any retained endpoint marked. Project each F mark to a nearest original rim site in the original graph, choosing one if necessary by additional independent labels. Every mark has such a projection within R. The probability of a projected mark within fixed radius l of the root is at most
\[
                          C_{\Delta,l}\eta ,
\]
by bounded-degree counting at the uniform rim sites. This bound does **not** involve R. It passes to the limit, with ties resolved consistently, since the distances for this fixed \(\eta\) are bounded. The same estimate holds for seeing any mark itself in that fixed radius.

Fix r. If there is a joint x of a hanging component within r of the root, either some mark is within r, or x survives in F unmarked. In the latter case there must be a mark in that hanging component, else its whole infinite connected interior survives in F, impossible by local finiteness and the distance-R condition since every approach to any line passes x. Every nearest line site to such a mark is a nearest line site to x, thus within r of x. Its projection is therefore within \(2r\) of the original root. This bounds the probability of a joint within r by \(O_{\Delta,r}(\eta)\). Send \(\eta\) to zero and then exhaust the radii. Consequently all edges belong to T. This use of projection is separate from fragmentation. It gives no finite-price assumption in the original graph.

### Finite arcs and the first infinite crossing

Every line edge has finite maximum almost surely, by (1), uniform rooting and visibility. Every other edge is on some proper passage between two line sites with no further line contacts, by the description of T. Use non-line edges for these proper passages.

A proper passage with ends on **one** limiting line has only finite maxima almost surely. Otherwise there is a positive root probability of witnessing such a passage of bounded logical length with bounded index gap on the line and some infinite maximum. This follows by visibility and countable exhaustion, taking the witnessing end as root. It produces \(\Omega(m_i)\) finite witnesses with the indicated bounds and diverging maximum on a subsequence, by testing each fixed threshold before a slow diagonal. Keep a positive fraction with disjoint supports including their bounded replacement intervals, by bounded degree. These replacements can be made together in a single logical path, opening the rim at one location and discarding intervals crossing it. This contradicts (1).

A proper passage directly between differently colored lines likewise has only finite maxima. The same extraction at fixed bounds and fixed colors gives disjoint paths from one colored rail to another, with no other rim contacts. Apply (3) and its summed version with \(E_i=R_i\) and \(c=1\). This too is impossible.

Now suppose, on the event with at least two colors, that some proper passage has an infinite maximum. Form a connected graph of the lines, joining two different lines whenever there is a proper passage between them. Each such adjacency is witnessed by an individual finite logical path. Give a line L the integer distance \(d(L)\) to the nearest line of different color in this graph. Every distance is finite. Among lines incident to any infinite-price proper passage choose the **minimum distance** d. We need existence only and no invariant tie breaker. Work on this invariant positive event, further fixing d if necessary.

Take an offending passage from a site v of a line V to a site u of a line U with \(d(U)=d\). Both lines have the same color A. Take a shortest chain of d adjacencies from U to a line of another color B. All intermediate lines have color A and smaller distance. Every adjacency on this chain admits a finite-price passage. For \(d\ge2\) this follows because each edge touches an intermediate line, and for \(d=1\) from the different-color case. Joining by finite segments on the intermediate lines and erasing loops gives a finite-price path from some site of U to a B site, with no further U visit and all line visits short of its last one on color A. These assertions concern finite logical paths, and price finiteness concerns every slot along them.

By stationarity on U, bounded witnesses of this kind occur arbitrarily far along U, with their own fixed finite length and price bounds on this realization. To justify the use on a line picked only by existence, apply the line shift to each of the countably many tests specifying colors, integer bounds, and a rooted start on its own line, with no further visit to that line and first hit of a different color at the end. For each stationary test, occurrences on the root line are almost surely absent or recurrent in both directions. This follows by recurrence and countably many shifts. Visibility transfers the assertion simultaneously to every line. The test can use the entire decorated graph. An invariant conditioning preserves line transport. Thus the particular chain originally found is needed only to supply one occurrence for some finite bounds.

Choose an occurrence disjoint from the offending passage by bounded degree and finite length. Continue the offending passage along U from u to this new start and then along the chosen path. This makes a simple path starting at v on color A and ending on color B. Its initial part up to the next A contact is the offending passage. All later prices are finite. Only A contacts occur before the B end, although their number and order need not be the same across occurrences.

These properties now give a positive probability of a root witness with fixed bounds on total logical length and on the **sum** of the maxima after the initial offending passage. Use visibility at the v ends, the finitely many colors, and countable exhaustion once more. In making the finite extraction, require only the indicated contact pattern with respect to the **colors and rim visits**, not the global line identities or distances. The resulting tests at each fixed price threshold are local. After greedy disjoint thinning these give \(\Omega(m_i)\) paths as in §1 on the two actual color intervals of the finite rim, with \(p(E_i)\) uniformly tending to infinity and \(p(R_i)\le 2p(E_i)\). This contradicts (3) summed over scales since \(m_i=\Omega(M_i)\). It proves the claimed full finiteness.

In particular one can use this proof whenever the distinct-color event itself has a finite witness of positive root probability, for example from a positive density of bounded logical crossings between two fixed separated rim intervals. Only the original contacts of a single finite rim and genuine independent slot prices were used. No mass transport weighted by the off-line volume is asserted.

This is a written proof relying on the linked structural and additive results. The [finite controls](check_extra_touches.py) and [receipt](check_extra_touches.txt) reconstruct both record paths in all paired order patterns through five A contacts per record. They test 116,222 bin turns and the associated interval inclusions. They also check the fixed-cap insertion arithmetic in the companion transfer. These computations are not a formal verification.
