# No short returns changing a sparse ordinary path

31 December 2026 UTC. This is an ordinary-count consequence. It applies also to a segment with fixed outside passage and an available unit adjustment on that outside passage. No repeated incidence, hidden degree cap or ordering of the receiver set is needed.

## 1. No short access to a sparse set

Let P be a simple physical path of m edges in a finite simple graph. Suppose the number k of distinct simple lengths between its ends of size at most \(2m\) is \(o(m)\). Use any sets Y of \(o(m)\) actual sites, on P or off it. Then for each fixed r, only \(o(m)\) P sites outside Y have a path to Y of length at most r with no further P visit except possibly its final site.

First suppose given a linear family with distinct such starts, avoiding Y internally, and private except for the final labels.

* At labels on P, a short return matching its own span has a start within r of its assigned label. All such starts cost \(O_r(|Y|)\). Among the others, bounded changes at distinct starts in [short path changes §1](short_path_changes.md#1-bounded-changes-at-distinct-positions) give the contradiction by (2) of [the prefix volume lemma](short_prefix_volume.md#3-counting-short-changes). The edges are off P since we excluded returns matching span.
* At labels off P, greedily retain starts at mutual P distance at least \(4r+4\), losing only a fixed factor. Keep the stars at each remaining common label, discarding stars with fewer than three leaves. Each star is the tree of its retained arms. Their total leaf count is still linear since there are \(o(m)\) labels. Exactly as in [the spaced tree test](short_prefix_volume.md#5-making-p-longest), in this restricted system P is longest: each tree traverse costs at most \(2r\) and all retained P visits use distinct leaves. Every tree triple is strict. The [ordinary tree estimate](tree_normalization.md#an-ordinary-terminal-count) gives \(\Omega(m)\) prices, all at most m. This is impossible.

For general accesses, first truncate each at its first Y visit. If a maximal such private subfamily is sublinear, its open sites form a set of \(o(m)\) sites disjoint from P and Y. Every remaining access must meet it internally. The first hit supplies an access of length at most \(r-1\) to this smaller-radius target, contradicting induction on r with the empty zero-step case. This proves the bound including arbitrarily overlapping wires. A path of bounded length from P to Y allowed to visit P repeatedly need not be a proper access; the last-visit version is what has been proved.

## 2. All short returns are exact, locally

Outside \(o(m)\) P sites every proper P-ear of length at most r beginning there has length **exactly** its P span. Indeed choose a maximal collection of changed such paths at different starts with disjoint open interiors. It has size \(o(m)\) by the bounded-changes estimate with this fixed cutoff. More explicitly, one can use a maximal family with disjoint tips also, bounding its size by the same estimate. Every other changed path has a tip in the tip set of this family or hits one of its interior sites. Except for starts in that tip set, a first hit of the interior or an end at one of those tips then contradicts §1. Thus this assertion is about every path out of a good start, not merely an upper bound on the size of a matching.

A further useful form is obtained by any diagonal choice of radii tending to infinity sufficiently slowly. Off the resulting exceptional set, all proper walks of length within the radius with different P ends have at least their P span, by loop erasure. In particular, for fixed r, the \(o(m)\) exceptional P sites can be padded by their r-neighborhoods **along P** and removed. Then for any remaining P site v and any P site w with ambient distance at most r,
\[
                               d_P(v,w)=d_G(v,w).
\]
Read the consecutive P visits of a shortest path from v. Each step is a P edge or a proper ear at a good site, so the successive contacts stay within the padded length and the sum of the spans is the total length.

## 3. Few bounded nonbare first incidences even at high degree

Use the rigid witness and genuine activation exclusions of [sparse rigid sealing](sparse_rigid_sealing.md#1-setup-and-conclusion). Suppose also that the actual reference P has k as in §1, with the terminal price test translated back when needed. The following short-access version is in **logical steps**. The marker is never used.

For every fixed r, a set of \(o(m)\) logical sites Y attracts only \(o(m)\) distinct starts outside Y by any proper logical approaches of length at most r, with no further logical P visits except perhaps the endpoint. In fact, first handle a private family with disjoint supports except at the Y ends. The nonbare ones are negligible on P-ended labels by the sealing result, and likewise on off-P labels up to one arm per label. In the bare case they are actual short physical paths, so §1 applies. They cannot hit the internal vertices of P slots since those vertices are not logical. For the general case use the decreasing-radius proof of §1 in the logical graph, still applying the sealing test just to private subfamilies.

Consequently **every** proper logical return of length at most r to P out of all but \(o(m)\) logical P sites is bare and exact. Apply the same argument as in §2, now cutting at a maximal matching of short returns containing a nonbare edge. The matching is small by sealing. A first visit to the union of these paths is a short logical approach to a sparse set, so even shared-interior and repeated-label configurations have the claimed exception bound.
