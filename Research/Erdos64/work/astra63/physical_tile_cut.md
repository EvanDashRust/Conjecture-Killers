# The physical circuit tile bound without a raw test or a 3-connected completion

Use N for the one-defect order minimum. Every edge in this note is a physical unit edge. All the comparisons use genuine finite subgraphs. We use [ordinary unit variation](spare_unit.md), [bare embedded loss](embedded_loss.md), [the damaged margin](damaged_margin.md), [signed growth](linear_signed_count.md) and the [explicit interval loss](route_trim.md#an-explicit-interval-loss), with their respective dependencies. Neither W nor V is imposed.

## A through core either varies by one or is short

Let P be a connected, simple, dyadic-free graph below N. Prescribe two distinct sites s,t and count by z all sites of degree less than three, including also both terminals whether or not deficient. If the actual simple \(s,t\) path lengths have no consecutive pair, then
\[
                |\text{terminal core of P}|\le C(1+z)           \tag{1}
\]
for an absolute C. Order here counts sites, even when there are many edges. The core is the union of paths from s to t.

The core R is the chain of blocks and bridges from s to t, and is induced. Each component hanging off it attaches at just one joint, and contains a deficient site. Otherwise restoring its joint, then pruning a possible leaf, gives a smaller one-defect example. Thus marking the original z sites of R and the joints of hanging components costs at most z marks. Off these marks every R site has its original full star in P.

If some nonempty unmarked set U in R has at most two outside neighbors, take one connected component A of U. Every vertex of A belongs to a simple \(s,t\) path. Since A avoids the terminals, a visit to A must have two distinct outside contacts. Thus A has just two, say x,y. Keep A and all its incidences in R, adjoining x,y but no possible edge \(xy\). Every site of A retains degree at least three. Every site of A lies on an \(x,y\) passage inside this piece, since a path through it with ends s,t must visit A once between those contacts.

Consequently this is a chain of blocks from x to y. At least one nonbridge block occurs, since the nonempty interior cannot be a path of bivalents. The entrance and exit in each nonbridge block have degree at least two in it, and all its other sites have degree at least three. In fact both ends must be bivalent by the comparison below N. Its unit pair therefore exists. Use this change and fix every other chain transit. Both resulting routes substitute into the same old \(s,t\) path, since the exterior of that path avoids A and meets the changing portion only at the contacts. This gives a consecutive pair, contrary to the hypothesis.

The three-neighbor condition for [bare embedded loss](embedded_loss.md) now holds on R outside the marked sites. Thus (1) follows, also with the computable coefficient of [effective bare loss](effective_embedded_loss.md). A large bicomponent behind a joint was not presumed to have bounded order. Only its one joint was charged.

## Longest physical cycle

Let G be finite simple dyadic-free of order at most N. Let C be a longest physical cycle, of length m. Use disjoint tiles exactly as in [the circuit cut](circuit_tile_cut.md#the-cut-inequality) except that the graph need not have any marker or completion. Each tile \(P_i\) is connected and meets C precisely along its nonempty arc \(I_i\) of \(t_i\le B\) edges, here \(1\le B\le m-2\). Tiles have disjoint sites except for possible common consecutive endpoints, and disjoint edges. No part of a complementary C arc is included in a tile. Count \(z_i\) as in (1), using degree in the tile and including both arc endpoints. Put \(v=m-\sum_i t_i\).

Then
\[
          \boxed{m\le C_0\left(v+\sum_i z_i+B\log_2(2B)\right).}      \tag{2}
\]
In particular this applies to the physical one-defect minimum itself if it exists. The only comparisons requiring strict order are inside tiles, each of which omits at least one actual cycle site.

Indeed the terminal maximum of tile i is **exactly** \(t_i\). Its longer replacement could be closed by the untouched arcs of C to contradict maximality. For \(t_i>J z_i\) with J sufficiently large, (1) gives a unit pair and the damaged margin gives \(t_i-2d_i\ge\xi t_i\) for an absolute \(\xi>0\), where \(d_i\) is the minimum. The tile deficit costs at most \(3z_i\) in the physical estimate. Its signed cardinality \(q_i=|3A_i-A_i|-1\), for the full through menu \(A_i\), satisfies \(t_i\le 100000(1+\lceil\log_2(t_i+1)\rceil)q_i+5z_i+1\). Hence the unit-width and signed-count inputs of the explicit loss proof apply with \(H=B\), as in [the tile arithmetic](circuit_tile_cut.md#arithmetic-with-full-menus).

Use every tile satisfying this threshold together. Their actual sum covers an interval with total endpoint loss at most \(2^{38}B(1+\lceil\log_2(B+1)\rceil)\). All other arcs use their actual original unit edges. These are simultaneous physical substitutions. The cycle interval has lower endpoint at least three and misses the dyadics, so its excess is negative. With \(T=\sum_{i:t_i>Jz_i}t_i\) this implies
\[
       \xi T \le m-T +2^{39} B(1+\lceil\log_2(B+1)\rceil).
\]
Now \(m-T\le v+J\sum_i z_i\), proving (2). This longest-cycle form pays one logarithm of the actual tile size. No pricing of other edges or cap on the size of G has been used in the estimate.

## Finite consequences and scope

The [edge hitting and packing proof](circuit_tile_cut.md#unconditional-simultaneous-edge-routing) now works on a physical graph of order at most N, charging original deficient sites and no marker. In detail divide the m rim sites into consecutive classes of at most B sites, taking \(p=\lceil m/B\rceil\). Let k be the maximum number of edge-disjoint paths with tips on C in different classes, open interior off C and no C edge. The line-graph construction in that proof gives a hitting set J of at most \(2k\) edges outside C. One may also see this by assigning distinct nonzero integer labels to the terminal incidences in that construction according to class, oriented into the auxiliary graph. The nonzero-path theorem gives the stated edge deletion.

After deleting J every component off C contacts at most one class, and any surviving chord has both tips in one class. Use the arc of that class, all its surviving off-rim pieces with their incidences, and all surviving chords there. Omit singleton class tiles. The p intervening rim edges account for all uncovered edges. The total degree loss is at most \(2p+2|J|+d\) sites, where d is the number of sites of G with degree below three. Apply (2) to get
\[
                          m\le O(k+p+d+B\log(2B)).
\]
This uses the cited nonzero-path theorem on a graph whose edges are **physical incidences**, with no simultaneous vertex-disjointness conclusion. At a hypothetical order minimum choose \(B=\lfloor m/\log^2(2m)\rfloor\) for growing m. There must be \(\Omega(m)\) such crossings. The count applies before passing through any failing smaller ordinary pole.

The same construction with a vertex hitting set costs the number of incidences at that set. A high label may represent many of these. Neither the cut itself nor (1) gives a weak arm through an arbitrary hanging two-terminal body. A further vertex-transfer argument is needed for a no-raw application to unrestricted degree.
