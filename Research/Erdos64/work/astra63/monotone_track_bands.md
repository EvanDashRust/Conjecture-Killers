# A quadratic transversal for all cross-rail paths on maximum tracks

29 December 2026 UTC. Written finite argument using the [flow potentials](dual_tracks.md) and [clean height bands](clean_band.md). All replacements use actual independent slot choices. No degree bound, comparison at a fresh graph or raw interval condition is needed.

## 1. Statement

In a finite simple 3-connected graph R take disjoint marks e,g. In \(G=R-\{e,g\}\), each edge is either bare of cost one or has a nonconstant finite menu of positive integer prices. Different edges of a simple linkage can use their prices independently. Assume the bare graph has no square or octagon.

Choose a linkage P,Q of maximal total price from the e ends to the g ends in either pairing. Let V be the set of all linkage totals and \(f=|V|-1\). A rung is a simple path between these rails, missing both internally. A resource means a direct edge between rail sites outside the original rail edges, or a component off the two rails with all its contact edges back to them. Multiple rungs may be in one resource.

**Theorem.** In any vertex-disjoint family of rungs, a strictly increasing sublist has \(O(f+1)\) members and a strictly decreasing one has at most \(f+2\). Here the first tips are put in P order and the second tips read in Q order, with both rails oriented from source to sink. Thus some \(O((f+1)^2)\) vertices hit **every** P-to-Q path in G, allowing hits on the rails. Indeed Erdős–Szekeres bounds the packing of rungs, any P-to-Q paths can be trimmed to rungs, and vertex Menger applies. Only disjointness in the packing is required, with no restriction on repeated targets among paths being hit.

For the decreasing assertion fix one available price \(p_i\) on each rung. For \(i<j\) crossing on these two rungs gives the saving
\[
     S_{ij}=\operatorname{dist}_P(x_i,x_j)
            +\operatorname{dist}_Q(y_j,y_i)-p_i-p_j\ge0 ,
\]
where \(x_i,y_i\) are the contacts and both distances here mean actual original rail costs. For \(i<j<k\), \(S_{ik}=S_{ij}+S_{jk}+2p_j>S_{ij}\). Thus even the first rung paired separately with each later one gives the stated bound.

## 2. Long rank intervals in an increasing list

Take n rungs with \(x_1<\cdots<x_n,\ y_1<\cdots<y_n\). Give a P site rank equal to the number of \(x_i\) up to and including it. Use the analogous rule on Q. The two positions of each prescribed rung have its index as rank. Every resource has a rank interval from the least rank of a contact to the greatest. Different resources have disjoint interiors, but are allowed shared rail contacts.

Consider a resource with rank interval \([a,b]\) of length \(m=b-a\ge20\). We produce \(\Omega(m)\) excess choices of total linkage length, using only the portions of the rails of these ranks, this resource and the intervening rungs.

If at least \(m/2\) of the strictly intermediate rungs belong to this very resource, it is a component with at least \(m/2\) distinct contacts on P. Fix a tree inside it joining one neighbor of each such contact, and add that contact as a pendant leaf by one incident edge. Fix prices on the whole tree. A tree path between two contacts can replace their span on P, with Q unchanged, so costs at most the span. The savings from its first P leaf to the successive later ones are strictly increasing. Indeed for three leaves in order, the difference of the lengths from the first to the other two is at most their mutual tree distance minus two, by their pendant edges. This pays the desired amount inside the interval.

Otherwise take a proper passage between sites achieving the extreme ranks of the resource, holding its prices fixed. Discard rungs in this resource and use the remaining strictly intermediate rungs at fixed prices. They are disjoint from the passage and one another.

* If the extreme contacts lie on one rail, use the passage as a bypass on that rail. On the other rail one can make disjoint detours via pairs of interior rungs and the intervening bypassed segments.
* If they are on different rails, let the passage go from P at rank a to Q at b, exchanging names if necessary. Use the P prefix, the passage and the Q suffix as one through path. On the other path start on Q, cross to P at the **last** usable interior rung, and finish on P. One can make the same disjoint detours on Q using the earlier usable rungs and their P segments. This exchanges the downstream names, which is permitted.

Group the available detour rungs in consecutive triples. For a pair i,j the change from following Q, for example, is
\[
          h_{ij}=p_i+p_j+\operatorname{dist}_P(x_i,x_j)
                                     -\operatorname{dist}_Q(y_i,y_j).
\]
For an ordered triple \(i,j,k\), \(h_{ik}=h_{ij}+h_{jk}-2p_j\), so at least one change is nonzero. Use that change or zero independently in each triple. This supplies \(\Omega(m)\) excess choices by elementary addition.

Take a greedy list of the long closed intervals in decreasing length, dropping all intersecting intervals at each choice. Each dropped interval is contained in the triple enlargement of its assigned one. The selected constructions compose. Their rail portions are disjoint in the same two orders, the selected extreme resources are different, and no used interior rung can belong to an extreme resource from another selected interval, since both its contacts would then have rank outside that other interval. The remaining rungs already have disjoint interiors. Linkages between successive pairs of rail sites concatenate regardless of earlier switches. Thus the sum of the selected m's is \(O(f)\) by \(|A+B|\ge|A|+|B|-1\). The union of **all** resource intervals of length at least twenty therefore covers only \(O(f)\) integer ranks.

## 3. A local interval cannot be rigid

Take 400 consecutive interior ranks not covered by the long resource intervals, renumbered \(0,\ldots,399\) for this paragraph. Include all sites of these ranks on each rail as two rail segments. Keep these segments and all resources with every contact in them, denoting this graph by H. The two first sites play the source roles and the two last sites play the sink roles. Every local linkage in either pairing extends to a global linkage by the unchanged outer rail portions. Also every resource touching ranks \(20,\ldots,379\) has all contacts within the segments, since its whole rank interval has length below twenty.

Suppose all local linkage totals in H agree. Every slot on any such linkage must be bare by independent variation. On H use auxiliary lengths one for bare edges and zero for nonbare. All local linkages still have the same length.

### No mandatory inner sites

Every site off the original rails is missed by the original linkage. Each rail site v at any rank from 50 through 349 can also be missed by a local linkage. Otherwise by vertex Menger there is one other site w whose removal in \(H-v\) separates the two source sites from the sinks, allowing w itself to be a port. It must be on the other rail, which otherwise gives an intact passage. The ranks of v and w differ by at most one. Indeed at a difference of at least two take the intermediate integer rank next to that of v in the direction of w. Its prescribed rung is in H, avoids both sites and connects a surviving source prefix on one rail to a surviving sink suffix on the other.

Thus v,w are both in the interior of the segments. In \(R-\{v,w\}\) take a connection from the portion of the two full rails before these two sites to the portion after them. Some consecutive visits to the rails are on different sides. The two marked edges each join sites on the same side, so this crossing occurs through an actual resource. Its earlier-side contact has rank at most the larger deleted rank and its later-side contact at least the smaller. Therefore its rank interval contains a rank in the chosen window. This includes the case that the two deleted ranks differ by one and the indicated contact ranks are reversed. The resource has rank interval of length below twenty, so it lies in H with contacts in the retained interior. This crossing contradicts the supposed separation.

### Exact heights in the middle

Use the [unit-capacity flow calculation](dual_tracks.md#2-prices-on-internal-vertices-only) in H. It requires a minimizing linkage, with no need for global 3-connectivity of H. Equation (1) there with \(D=0\) forces the internal toll to vanish at **every site that any linkage can miss**. All edges in the original linkage have zero directed slack. Thus there is an integral potential rising by exactly one on both rails throughout ranks 50 through 349. On every other edge between such sites or off-rail sites its absolute change is at most one if bare, zero if nonbare. Indeed both directions are allowed there and the tails have zero toll. We never use any boundary-port toll or a passage forced through a virtual edge.

Apply [the local component and flip tests](clean_band.md#2-local-components-have-only-two-internal-vertices) to the rank-50 through rank-349 segments as the two height intervals on the original rails. They need not have equal endpoint heights for those two tests. The graph with 3-connectivity is still R. Each component with all contacts in this band is present in H in full, and every required height inequality holds. Consequently there is no off-rail component touching ranks 100 through 299. In detail, its contacts would be within 19 ranks of that site, so it is local. It must be a single edge with two contacts on one rail at gap three, and at least one of the two middle sites at this gap has to meet an exterior connection. But the middle sites are still between ranks 78 and 321, since a rail edge changes rank by at most one. Every resource touching them has all contacts between ranks 50 and 349 and is local, a contradiction.

In particular the rank-200 prescribed rung is a direct edge. Its two contacts differ in height by at most one. Delete the P contact and the Q site of the same height, which is at most one rail edge away from the Q contact. By 3-connectivity in R there is again a crossing between the earlier and later sides of the two rails. As above this crossing must use a resource of rank span below twenty, now with all contacts between ranks 100 and 299. A component there has just been excluded. A direct edge between the two sides would have height difference at least two, also impossible.

This contradicts equality of local linkage prices. No global width bound or requirement that an arbitrary edge be on a local linkage has been used.

## 4. Summing the windows

Partition the interior ranks into disjoint intervals of 400, dropping a final incomplete interval. Only \(O(f)\) of the complete intervals can meet a long resource interval by Section 2. For every other one use the variation just proved. Their local linkages compose with the intervening rail portions. Indeed each window includes only resources with every contact in it, and different windows have disjoint sites on both rails. Thus the number of such windows is at most f. This proves the claimed linear increasing bound and finishes the transversal proof.

In the physical setting the argument works on the original logical rails with the full slot menus. Chords or components within a single slot of a rail are not extra cross-rail paths. Every physical rung with its interior off the physical rails has its contacts at logical rail sites, since the slots have no other external contacts. Its projection onto whole slots is a logical rung. Distinct physically disjoint rungs remain disjoint after this projection. Conversely a cut of logical vertices hitting every logical rung also hits all such physical rungs at those same vertices.

[Finite controls](check_monotone_track_bands.py) check rank separation and arithmetic of both orders. The [receipt](check_monotone_track_bands.txt) is separate from the geometric proof.
