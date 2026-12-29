# A short differing arc at a macroscopic gap

29 December 2026 UTC. An elementary path comparison and an application of [cycle stretch](cycle_stretch.md). The common prefix and suffix are included in the objective. We treat simple terminal paths as undirected routes traversed from the same specified first terminal to the same last terminal.

## A comparison with two path colors

Take a finite graph and color the simple s,t paths red and blue, using both colors. Let p bound their lengths. There is a differing pair
\[
                               A R B,\quad A S B
\]
with R and S internally disjoint paths between the same two sites x,y and otherwise avoiding the common prefix A and suffix B. To see this fix one path and change the other toward it. Follow their common prefix to the first disagreement and take the first path to its next hit on the remaining second path. Replace the intervening segment of the second path. The result is simple and agrees on a strictly longer prefix. Some step changes color.

Write \(T=|A|+|B|\) in edges, \(r=|R|,\ s'=|S|\), \(C=R\cup S\). Minimize
\[
                              T+\lambda(r+s')                  \tag{1}
\]
over these differing pairs, where \(\lambda=1+\epsilon\), \(0<\epsilon<1/10\). Take \(0<\delta\le1\) and assume \(\epsilon<\delta/20\). We claim that if **both** \(r,s'\ge\delta p\), then
\[
                  d_C(v,w)\le \max\{20/\delta,\lambda/\epsilon\}
                                         d_G(v,w)               \tag{2}
\]
for every pair on C.

It is enough to check every proper ear of C, allowing a chord, then split a shortest path at its visits to C. We may assume its length is less than \(\delta p/10\), since C has length at most \(2p\).

### Avoiding both tails

Suppose the ear, of length j, also avoids the open parts of the two common tails. On one side R let the distance along R between the two hits be u. Substitute the ear. If the new path has the color of the R route, compare to the S route to get \(j\ge u\). Otherwise compare to the R route itself. The decrease of (1) would be
\[
                   \lambda(s'-j)+(\lambda-1)(r-u).
\]
This is positive for \(j<\epsilon d_C(v,w)/\lambda\). The same argument works on the other side.

For hits on the two different arcs take the portions of lengths u,v from x to those hits on R,S respectively. Use the R prefix, the new ear and the S suffix. If this differs from R in color, comparing to R would decrease (1) by
\[
                            \epsilon u+\lambda v-\lambda j.
\]
If it differs from S, comparing to S decreases it by
\[
                       \lambda(r-u)+\epsilon(s'-v)-\lambda j.
\]
Both quantities are positive for the same strict shortness test, impossible.

### Attachments from a tail

Take a path of length j from a site on the common prefix at distance h before x to a site w on C, internally off the entire union of the two paths. Allow the initial site to be the first terminal. When w is x, using the new prefix for both routes shows \(h\le j\). Otherwise choose the arc R containing w and put \(u=d_R(x,w)\). Follow the new prefix up to w and then the R suffix. If this differs in color from R, using those two routes decreases (1) by
\[
                 \lambda(s'-j)+\epsilon(r-u-h)>0 ,
\]
since \(h\le p\). Hence it has the same color as R. The comparison to S now gives
\[
                              u\le j+\epsilon h/\lambda .       \tag{3}
\]
In particular w cannot be y.

We can also follow the new prefix through w, return on R to x and use all of S. If this path has the color of R, comparison with S gives
\[
                              r-u\le j+\epsilon h/\lambda,
\]
contrary to (3) and \(r\ge\delta p\). So the two new paths have different colors. They share the new prefix and old suffix and differ on exactly C. Thus \(h\le j\) by (1) and \(d_C(x,w)\le2j\) by (3). Reversing gives the corresponding assertion at y.

For an ear meeting the two common tails internally, take its first and last such hits. The preceding argument applies to those end portions, counting a single old edge along a tail directly when necessary. If the hits are on the same tail, their positions on C are within twice the total ear length of one another. If on different tails, use a connection between consecutive hits on different tails, of length q, from the prefix at distance h before x to the suffix at distance k after y. It gives a new terminal path differing in color from at least one old route. Comparison with that old route would decrease (1) by
\[
                   \lambda(t-q)-\epsilon(h+k),
\]
where t denotes the length of the other arc. This is positive since \(t\ge\delta p,\ q<\delta p/10,\ h+k\le p\). Thus (2) holds even with multiple hits on the common tails.

## The application

Suppose G is 2-connected, finite, simple and dyadic-free of order at most N, with \(o(p)\) bivalent sites, p its maximum simple s,t length tending to infinity. Suppose successive actual prices have gap at least \(\eta p\) with \(\eta>0\) fixed. Color prices below and above the gap differently. Every differing pair has its larger arc of length at least \(\eta p\). The circumference is at most \(2p\) by two disjoint terminal approaches to any cycle. If both arcs in the minimizing pair had lengths at least \(\delta p\), (2) would contradict [the stretch theorem](cycle_stretch.md).

Consequently there are differing pairs with the following simultaneous properties, after diagonalizing \(\delta,\epsilon\) down sufficiently slowly.

* Their smaller differing arc has length \(o(p)\).
* Their union length is within \(o(p)\) of the least union length of any differing pair with a single differing cycle. Indeed the penalty above that objective in (1) is at most \(2\epsilon p\).
* Their larger differing arc is of linear length, and the part of the short route outside the differing cycle may still be long. An ear of C internally missing the two tails has length at least \(\epsilon/\lambda\) times the shorter cyclic distance, even when the smaller arc is tiny, by the first cut calculation.

The last factor is not uniform in the diagonal version. For fixed \(\delta,\epsilon\) the inequalities retain their stated finite constants, with the small arc below \(\delta p\). This isolates a remaining case, without claiming the gap impossible. No parity is imposed on the two colors in this application.

The [finite tests](check_short_differing_arc.py) compare perturbed minimizing pairs for arbitrary binary path colors, both tail orientations and direct shortcut costs. They also check the length potential in [short generators](short_generators.md). [Receipt](check_short_differing_arc.txt). These are geometry and arithmetic checks, independent of the order and limit assumptions.
