# The final portion of a long passage to an apex

31 December 2026 UTC. This is a local estimate for deletion of one apex. It distinguishes the unrestricted maximum of an inner x-to-z passage from the much larger maximum one might obtain by continuing to the apex y. All prices are actual costs, on the original slots.

## Statement

Let the scale \(H\to\infty\). Work with a finite simple logical graph with private full through slots as in [ordinary decomposition](general_pole_geometry.md#physical-bodies-and-decomposition). Its physical expansion is simple, dyadic-free and strictly below N. Take distinct sites x,z,y and a connected open part U, with its internal edges and its incidences to these three sites, and no other edges in the test. Allow no incidence to y as a trivial case. Suppose:

* All but \(o(H)\) internal sites have their physical stars full in the test. When y is deleted, **every** internal site and every remaining slot in the test lies on an x,z passage, and the maximum physical price of such a passage is \(b=o(H)\).
* Every y incidence has true slot maximum at most \(H/4096\).
* Every simple logical path in the test with \(o(H)\) steps has total true minimum \(o(H)\).
* The number of different actual prices up to \(H/4\) of x,y passages, proper in the sense that they do not visit z, is \(o(H)\).

Then every such proper x,y price is below \(H/64\) eventually. The same holds at z if the last condition is imposed from z. The statement is uniform over a family with uniform little-oh bounds, by selecting any countersequence.

## Proof

Take a longest proper x,y passage R of price \(t\ge H/64\). It projects to a simple logical path \(v_0=x,\ldots,v_l=y\), using complete slots. Each used price is at most \(H/4096\), since all nonfinal slots also satisfy the bound b. The portion up through its penultimate site is a path in the y-deleted network.

Every simple logical cycle in the y-deleted network has at most \(2b\) edges. For example, add a formal xz edge if necessary. The result is 2-connected by the through-core assumption, so two disjoint approaches from x,z to different cycle sites are possible, and need not use the added edge. They yield a through path using the longer arc. The same conclusion follows just by using the block chain from x to z. We need this bound only on logical cycles.

Take a suffix from \(v_j\) of price
\[
                    H/256\le t'\le H/256+H/4096,
\]
by extending backwards until crossing the lower threshold. Its endpoint y will be retained. The prefix to \(v_j\) has price at least \(H/128\). Construct a tile consisting of this suffix, all its incident slots into y from sites of the suffix, all logical chords among suffix sites, and entire components off the logical R within U whose contacts to R and z are all on the suffix. Include all their contact incidences. Use full slot expansions everywhere, and take the component of the suffix.

We check that the only possible extra losses in this tile are on its first \(O(b+1)\) logical positions or at y. More generally any connection off the logical R between two R sites preceding y, avoiding z, has rail span at most \(2b\) in logical steps by the cycle bound. Any connection to z from an R site, otherwise missing R and avoiding y, forces the actual R prefix to that site to cost at most b: it extends by that connection to a simple x,z path. A component hitting both an internal suffix site and z or an earlier R site supplies one of these connections. The same holds at direct edges. Even if there are unboundedly many old incidences into y they all stay at this one terminal. Thus the tile has \(o(H)\) physical low sites including its terminals. Every \(v_j,y\) passage within the tile is proper and extends by the original prefix of R. Its maximum is exactly \(t'\). The [ordinary count](linear_terminal_unbounded.md#1-statement) gives \(\Omega(H)\) different tile prices.

To use those prices we need an affordable x-to-\(v_j\) prefix avoiding the whole tile elsewhere. If \(j\le 6b+10\) the original prefix at its true minima has this property. Otherwise take \(i=j-\lceil 3b+3\rceil>0\). Some x,z passage in the y-deleted test contains \(v_i\). Its approach from x costs at most b and misses z, though it could visit later sites of R before \(v_i\).

Given a path of at most b steps from x to \(v_i\), choose its first visit to the final strip of R before \(v_j\), stopping before completion at \(v_i\) if necessary. In detail use the **first R contact of index at least i** on the approach. Its predecessor on R in approach order has index below i, and the gap between the two is at most \(2b+1\) by the cycle bound or a single R edge. Thus this first contact has index less than j. The prefix to it has had no suffix visit, nor any visit inside a retained open component of the tile: such a visit before arriving at \(v_j\) or later would require entering via a suffix contact. Append R from that contact to \(v_j\), using its true minima. This is simple, since all preceding R contacts of the shortened approach had index below i, and the extra portion has \(O(b+1)\) steps. The prefix is now affordable and has the required avoidance.

All tile prices therefore give different proper x,y prices at most \(H/256+H/4096+o(H)<H/4\), a contradiction. This argument does not assume a quadratic vine upper bound is itself small compared with H.
