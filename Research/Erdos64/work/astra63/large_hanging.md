# A large hanging component forces an accessible weak piece

Use the embedded setting of [the moving price argument](deepest_price.md), with the [one-defect minimum](terminal_comparison.md) N and its growing-sequence convention, and the inputs of [small menus](small_price_menus.md) and [variable projection](variable_projection.md). In particular X is a finite simple dyadic-free subgraph of a finite simple 3-connected H with \(|X|\le N\). Let A be a packing maximizing total order m among at most h paths, \(h=o(m)\), \(m\to\infty\). Put every site with an incidence loss in \(C\), with \(|C|=o(m)\).

Use disjoint approaches in \(X-C\) from distinct sources on \(A-C\) to joints x, meeting A only at their starts, with one hanging component V per joint off A and C, having no neighbors besides its joint and C outside it. Use disjoint supports including joints, with each approach meeting its own body plus joint just at the joint. Write \(\ell\) for the approach length, M for the maximum simple cost from x via V to a first label in C. Require uniformly
\[
              M\to\infty,\qquad M\ge 10(1+\ell)^{4/3}.         \tag{1}
\]

**Conclusion.** All but \(o(m)\) records can be continued through their own supports to weak three-contact bodies with both labels on \(A\cap C\). They have successful individual folds, with entry socket accessed at cost at most \(D^{4/5}\) for D the dyadic floor of the larger full arm maximum. These D tend uniformly to infinity. One useful consequence is that for any fixed K the maximum collection of disjoint bounded-price nonneutral A-ears near these original sources is \(o(m)\), in the precise sense of [the short-ear test](bounded_patterns.md#the-short-ear-test). The earlier nearest-change argument required a bounded passage menu of gcd one or two in advance.

This result does not presume such a menu at any source. It is a written implication. The key is to follow a child of largest remaining price and account for the **whole prefix**, including its other attached branches, when a fold fails.

## The descent

Root the incidence tree of vertices and blocks of \(V\cup\{x\}\) at x, counting bridges as blocks. There is a single initial block since V is connected. For a block B with entrance u put U equal to everything below B excluding u. Write \(M(B)\) for the maximum simple first-hit cost from u through U to C. Each U has at least two actual exterior labels by full stars and 3-connectivity. Let
\[
 c(B)=\max(1,\operatorname{circ}(B)),\qquad
 l=1+\ell+\sum_{\text{earlier blocks}}c(B'),\qquad T=l+c(B).
\]
Every simple path inside B has length at most \(c(B)^2\) by [the vine bound](vine_triples.md). Between u and a prescribed other block site the minimum is at most \(c(B)\), and the maximum at least \(c(B)/2\) by two disjoint links to a longest cycle. The bridge case is immediate.

Take the child of largest M, descending into it if that price exceeds \(T^{4/3}\). Otherwise stop at B. Missing children count as zero. At a visited block \(M(B)>l^{4/3}\), including the first by (1). The cost l controls access by shortest routes, with a unit to spare. At a stop all child maxima are at most \(T^{4/3}\). The choice of the **largest** child gives
\[
         M\le 1+\sum_{\text{visited }B'} c(B')^2+T^{4/3}
            \le 1+F^2+(1+\ell+F)^{4/3},\quad
                        F=\sum_{\text{visited }B'} c(B').
\]
Indeed an individual first-hit route in a block goes either to a direct last edge or down one child. This comparison does not require choosing a child at the end of any particular longest route. By (1), \(F\gtrsim\sqrt M\) eventually. For example use
\((1+\ell+F)^{4/3}\le2(1+\ell)^{4/3}+2F^{4/3}\).
In particular \(T\gtrsim\sqrt M\). The stopping maximum itself tends to infinity. If l stays bounded, c grows and a route to a label through a nonentrance site can take the longer cycle detour. Otherwise use \(M(B)>l^{4/3}\).

At B fold all label edges of U to one apex, retaining u with just its edges to U. On success the [three-socket argument](geodesic_weak.md#physical-facts-for-a-weak-piece) gives a weak piece. Indeed u has one or two inward edges, the apex has exactly two edges, and the label sockets are distinct. The large body excludes any coincidence with a trimmed entry socket. This gives the usual 2-connected W, with full stars except at those three sites. Use short routes through the earlier blocks to access its spare at cost at most l. This is at most \(D^{4/5}\) eventually since the maximum from u exceeds \(l^{4/3}\). The same statement for bounded l follows from divergence. A label off A costs \(o(m)\) records by [the off-path estimate](ui_scales.md), since the maximum to that particular label diverges by the vine and cycle comparisons and the W has a unit change. We must still handle failures.

## A price change on the entire prefix

As in [the failed-fold analysis](deepest_price.md#when-the-fold-fails), each failure gives a power price \(P_0\) between different actual labels y,z. The price can be two. The physical supports are disjoint off C, and at each price the label graph is simple and dyadic-free. A fixed finite range costs \(O(|C|)\) times the number of prices, so in a positive-density family of failures we can assume \(P_0\to\infty\) uniformly. We have
\[
                P_0\le c(B)^2+2T^{4/3},\qquad T\gtrsim\sqrt{P_0}.
\]
If the opening is contained in a child, approach it up to a first hit from the child entrance and use both ends separately for the bound. Otherwise there is at most one contiguous passage in B. Each last label is accessed from a site of \(B-u\), say \(v_y,v_z\), possibly the same site, by a direct edge or a route down one child. These access routes cost at most \(T^{4/3}\). Use any one such route to y.

Keep as a bare core the entire block chain from **x** to \(v_y\), including B. This is a terminal core of order at least \(F/2\). Indeed a cycle of length c in a block needs c vertices, so the chain has at least \(1+F/2\) vertices even with bridges and the identifications. All its internal vertices have their H stars counting C and their private hanging branches, taken now from the whole original V. In particular the core is allowed to have many bivalents. It has only the two terminal exemptions. An arbitrary simple path in V with x has length at most \(O((1+M)^3)\) by [the block count](long_access_cut.md#statement). For clarity every visited block can reach a label beyond some nonentrance site, giving circumference at most \(2M\). Every root-to-leaf chain contains at most M blocks. A simple path therefore meets at most \(2M+2\) blocks. This verifies the path bound even on all the untouched earlier branches.

Group by dyadic floor \(E\) of M, for either chosen orientation of the opening. At most m records occur, still disjoint, with at most \(2m\) terminal marks and common Y equal to C. Apply [the small-menu bound](small_price_menus.md) with physical bound \(C_1 E^3\). Each core has order \(\gtrsim\sqrt E\), so the number missing the indicated short menu is
\[
                     O(m E^{-1/2}\log^{12}(2E)).
\]
Sum over the diverging dyadic tail. Do this also with the other orientation. Thus either prescribed contact can use the short menu outside of \(o(m)\) exceptions.

Prepend the original approach to x and append the fixed last route from \(v_y\) to y. No other A site is used, and every core passage works with these same connections. With b denoting the resulting maximum,
\[
          b\gtrsim \ell+F\gtrsim T,\qquad
                   b\gtrsim\sqrt M,\qquad b\le\ell+M .
\]
In the first comparison use growth to absorb the added unit in T. The menu diameter is therefore polylogarithmic in b. The analogous maximum to z also dominates T up to a constant.

## The final count

An off-A label now costs \(o(m)\) records by the [variable-menu arm bound](variable_projection.md#bin-and-point-projections). For the others orient each opening graph with bounded outdegree to retain a positive fraction private at y in each \(P_0\) class. Separate y and z globally by coloring as in the [original count](r1.md#using-the-power-witness-to-make-private-tips). The x-to-y core option has been checked in either orientation. The private packing tip is the **original source**.

To complete the third-arm check, approach a main maximum passage from z through the last branch to \(v_z\), continuing if necessary on a \(v_z,v_y\) arc in B avoiding u. Stop on the main passage at its first hit. A common \(v_z=v_y\) requires no arc. The hit is interior, since the approach avoids u and the labels are distinct. It cannot meet an earlier block before this hit. Its cost is at most \(T^{4/3}+c(B)\). Following the two sides of the main passage separately gives alternative prices of sum at least b and maximum \(O(b^{4/3})\). One is at least \(b/2\). The formal span to z is \(\gtrsim T\) by the independent maximum to z and packing optimality. Both this separation and the main price are thus \(\gtrsim\sqrt{P_0}\).

These are the [variable-menu three-tip hypotheses](variable_projection.md#the-three-tip-count), including the sum condition when z is in a small bin. They give \(o(m)\) failures, as required. The construction of the opening and the subsequent long and short choices have not been used simultaneously.

The hypothesis (1) is about the whole original component price relative to the access cost. The proof does not supply it at an arbitrary linked joint. In particular a very long access inside the return core can remain. [Controls](check_descent.py) · [receipt](check_descent.txt).
