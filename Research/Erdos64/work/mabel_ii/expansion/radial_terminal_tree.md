# Connecting all the inward contacts of one exterior component

2 January 2027 UTC. In [the additive distance test](radial_distance_damage.md) a single pair used its two true routes. When one external connected set receives many requests, one actual minimum tree inside can be charged at the cost of the **whole external tree** and the original losses. In particular no separate damage payment is needed for each prescribed pair at this boundary.

## 1. Statement

Use a simple dyadic-free X of order \(n\le2N\), strict one-defect comparison and the guarded aggregate inputs of [the distance bound](radial_distance_damage.md#1-result). Write \(r=C_c n^c\) for any fixed \(c>0\), or \(r=\exp(C\ln^{3/4}(3n))\) with the additional quantitative assumptions, rounded up with the constants for that calculation.

Let H be any connected actual subgraph of X, \(z_H\) its number of sites below degree three. Let S consist of \(l\ge2\) different sites in H. Suppose there is a tree L in X of price b edges such that its leaves are exactly S, each a leaf, and it otherwise misses H, using no H edges. Then a minimum tree F in H spanning S satisfies
\[
                        \boxed{|E(F)|\ll z_H+b+l r.}             \tag{1}
\]
No bound on the degrees in either tree is required.

For instance let Y be a connected nonempty set disjoint from H with h sites. For any l different H sites seeing Y, use one actual incidence per site and a trimmed tree within Y, of total cost at most \(l+h-1\). If those sites have mutual H distances above \(R\gg r\) at a sufficiently large coefficient, this gives
\[
                               l\ll(z_H+h)/R.                    \tag{2}
\]
Indeed disjoint intrinsic balls of radius \(R/3\) on the connecting tree each contain \(\Omega(R)\) edges. Consequently all sites of H seeing Y are covered in H by \(O(1+(z_H+h)/R)\) balls of radius R. The one required component is outside H. We do not assume a small diameter there. A different connecting tree in X with a smaller physical edge count is sufficient in (1).

## 2. One actual block

All leaves of F belong to S. The union \(F\cup L\) is 2-connected. Removal of a site outside S preserves one whole tree and every separated branch of the other still reaches S. At a site in S, the exterior tree loses a leaf only, and each surviving branch of F still reaches another site of S. The union is simple with a genuine cycle since it uses no common edge.

Take the actual nonbridge block B of \(H\cup L\) containing this union. Its own low count satisfies
\[
                          z_B\ll 1+z_H+b.
\]
Indeed the original union \(H\cup L\) has at most \(z_H+b\) low sites. Every newly low joint of B requires an original low site in a separate hanging part or at least \(N-1\) sites there by strict comparison, exactly as in [the block count](radial_distance_damage.md#2-one-graph-containing-exactly-the-needed-added-incidences). Thus at the chosen r the total failed price in disjoint two-ball domains of B is \(O(1+z_H+b)\).

## 3. Clear windows inside the minimum tree

Use the sites of S and all F sites of tree degree at least three as breaks. There are \(O(l)\) breaks and \(O(l)\) segments between successive breaks. Each segment is geodesic in H. Otherwise a shorter connection replaces that whole segment and retains connectivity of S, contradicting minimality after taking a spanning tree and pruning unnecessary leaves.

Sites at least \(10r\) steps inside a segment, measured from both of its ends, cannot be joined in H to any F site off that segment at cost below \(10r\). Indeed such a connection reaches one side of the two subtrees outside the segment. Retaining that side and the other side and the remaining portion of the segment, replace the subsegment to the indicated end by the new connection. All internal sites lost in this exchange have tree degree two and are not in S. This decreases the number of edges in a connected subgraph spanning S, even if the connection intersects the retained pieces or uses some of the deleted edges.

Tile each segment away from these margins with r-edge windows, losing at most \(21r\) steps per segment. Each window is geodesic even in B, since entering the exterior first requires reaching one of the S sites, all at H distance at least \(10r\). Thus the protected replacement witnesses remain in H. They miss all other tree segments and L. On their own segment they meet no site off the given window, by geodesicity and the two strict open balls. Replacements on different segments are disjoint by the same separation estimate. Taking alternating windows on each segment gives two disjoint-domain families in B, so the total lengths of failed windows are \(O(1+z_H+b)\).

## 4. Averaging counts on individual cycles

Choose a uniform binary even edge subset of \(F\cup L\). Every edge appears with probability one half, since the union is 2-connected and toggling a cycle through that edge pairs the two outcomes. A whole window is either absent or present. Decompose the even set into simple cycles. Each present window lies on **one** of the cycles by its internal degree-two condition. On any single cycle the successful windows it uses have independent actual substitutions, by §3 and the true structure of the two trees. Thus on that cycle the sum of their upper prices less twice their lower prices is bounded by its fixed length, by dyadic exclusion. It is not necessary for cycles in this decomposition to avoid one another.

Each successful window has this excess at least \(\mu r/2\) at the protected slopes, including rounding. Sum the separate inequalities and take expectations. Writing M for the total length of all successful windows gives
\[
                    (\mu/2)M\le b+|E(F)|-M .
\]
The uncovered part of F has length \(O(lr+1+z_H+b)\), proving (1).

[The finite controls](radial_damage_check.py) and [receipt](radial_damage_check.txt) cover the tree connectivity, parity of the terminal joins and indivisibility of windows on edge occurrences.
