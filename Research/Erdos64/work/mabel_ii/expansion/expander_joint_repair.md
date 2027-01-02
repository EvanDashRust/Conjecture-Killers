# A sum of prescribed distance losses with no nonlinear charge on low sites

2 January 2027 UTC. This records two refinements of [the distance repair theorem](radial_repair.md). The exponent in its nonlinear term can use the **actual number of specified components**, even with many other deficient components present. The result holds on a graph with arbitrary connectivity. This is useful after restoring two physical cuts that themselves have many incidences.

## 1. Statement

Take a finite simple dyadic-free graph H of order \(w\le 2N\) under strict numerical comparison below N. Let z count all sites of H below degree three. Delete a set Y of h sites. Prescribe \(l\ge1\) pairs \(x_i,y_i\) of different vertices, each pair in one connected component of \(H-Y\), the components for the l pairs all different. Use [the contact-tree and signed inputs](radial_repair.md#2-arbitrary-return-demands-at-the-deleted-sites) and one of the following exponents:

* \(\beta=1/2+(\delta/4)^2/10^5\) as in [signed power](signed_power.md#1-result), with \(0<\delta\le1/4\),
* any fixed \(0<\beta<p/(1+p)\) with \(p=1/(1-\delta)\) at the [stronger signed inputs](radial_signed_rate.md#1-result), using the same path exponent.

Then
\[
    \boxed{\displaystyle
        \sum_{i=1}^l
          \big(d_{H-Y}(x_i,y_i)-d_H(x_i,y_i)\big)
                  \ll z+w^{1-\beta}(h+l)^\beta .}               \tag{1}
\]
Different original shorter paths can share all their interior sites and visit Y in very different orders. The sum is over true distances after the same deletion. It does not supply a disjoint family inside any one component.

## 2. Counting only the requested components in a 2-connected block

First take H 2-connected. Use the coalescing in [the original proof §4](radial_repair.md#4-the-number-of-demands-for-many-different-components) on a shortest path between the prescribed sites for each selected component U. On encountering an excursion through one component W of \(H-U\), jump straight to the return from the last excursion in the same W. This needs one request between the two ordinary feet of the corresponding incidences, since their two Y ends are connected off U. The number of requests at U is at most \(c(H-U)\).

Contract every component of \(H-Y\) to one node, keeping Y real and simplifying. In a spanning tree of this graph the degree of each selected U is at least \(c(H-U)\). If there are m component nodes altogether, their degrees sum to at most \(h+m-1\), since the nodes are independent. Every **unselected** component node consumes at least one of these incidences when the tree has more than one site. Thus the total number of requests is at most
\[
                    h+m-1-(m-l)=h+l-1 .
\]
When h is zero there is nothing to repair. This subtraction is what removes the unrequested components even when they are arbitrarily numerous relative to h.

Use the original [simultaneous contact-tree bound](radial_repair.md#3-the-parts-of-the-trees-that-actually-cost-length) on the requests. It costs \(O(z+w^{1-\beta}(h+l)^\beta)\) distinct extra edges. At the stronger exponent substitute its signed estimate into the same isolated segments; the two cutoff charges there are absorbed since \(\beta<p/(1+p)\). After each reconstruction erase loops so no extra edge is charged twice. Different selected components use disjoint sets of ordinary edges. This proves (1) for the block.

## 3. The actual block forest

In each original block-site incidence tree of H mark every chosen end and every Y site. Keep the minimal subtree joining the marked sites there, ignoring trees with no pairs. There are \(O(h+l)\) marks and the summed degrees of marked and branching nodes in these subtrees are \(O(h+l)\).

A path between two sites follows the unique block route in this forest. Its entry and exit sites in each visited block are fixed real vertices, even if it visits other articulation sites within the block. The original distance is the sum of the corresponding block distances. Since \(x_i,y_i\) remain connected, the same holds for the distance after deletion, on the same route with all entries and exits surviving. A visited bridge has no change. A nonbridge block avoiding Y has no change either.

Consider just the contributing nonbridge blocks K that meet Y and are traversed by at least one pair. Each such center is adjacent to a marked Y node in the retained forest, since the incidence edge to this block is the unique route from that Y site. The number of these centers and their summed retained degrees are \(O(h+l)\), including the centers of degree two. The number of different Y incidences summed over these blocks is also \(O(h+l)\). Within one such K, two prescribed visits lie in different components of \(K-(Y\cap K)\); otherwise the surviving paths connecting their prescribed ends would connect different selected components of \(H-Y\). Thus no two visits use the same entry or exit. Their total number is bounded by the summed retained degrees.

The orders of the contributing blocks sum to at most \(2w\). Their total internal low count is \(O(z+h+l)\), as follows. Occurrences at marked sites or at joints on the retained incidence forest cost the summed degrees just bounded. At other sites the original lows cost at most z. Each additional low site needs an omitted branch incident to it. Choose one, restoring just the attachment. Off the attachments these branches are disjoint and none contains a mark. A branch with an original low site costs that site. Otherwise it has at least \(N-1\) ordinary sites, since at smaller order it would violate the sole-joint comparison, pruning the attachment if it has degree one. Only \(O(1)\) such large branches fit in H.

Apply §2 in each contributing block and sum by Hölder. This gives
\(O(z+h+l+w^{1-\beta}(h+l)^\beta)\).
Since \(h+l\le w\), the linear \(h+l\) is absorbed. The block distances sum to the desired differences, proving (1).

[Finite checks](expander_metric_checks.py) exercise 1,909 real block visits, including 1,577 visits involving a deletion. [Receipt](expander_metric_checks.txt). The tests concern the finite geometry, independently of the signed-distance input.
