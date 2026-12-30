# Passing two marked edges in a three-contact interior

30 December 2026 UTC. This is a finite logical routing lemma. It does not assign prices, require the marked edges to be a matching, or infer the degree hypotheses from a physical minimality argument.

## 1. Statement

Let F be a finite simple 3-connected graph and let \(U\subset V(F)\) induce a connected subgraph with precisely three outside neighbors \(x,y,z\). There are at most four edges from U to its complement. Thus the three contact multiplicities are either \(1,1,1\) or \(2,1,1\) in some order. Make the following further assumptions.

* For each contact with just one edge into U, the inner end of that edge has degree at most **three** in F.
* If h is a cutvertex of \(F[U]\), then h has at most **two** neighbors in each component of \(F[U]-h\).

Mark at least sixteen distinct edges of \(F[U]\). For **any one specified contact** there is a simple passage from it to one of the other two contacts, with nonempty open interior entirely in U, using at least two marked edges.

Consequently at least two different unordered contact pairs have this property, since the graph of good pairs on three vertices has no isolated vertex. One contact is therefore on two good pairs. The passages used to certify different pairs need not coexist. If a marked edge has a compressed center as one end, interpreting this statement as two different child visits requires the further convention of at most one marked edge per child.

## 2. The prescribed-edge test

Use a prescribed edge e of a simple 3-connected auxiliary graph. Suppose at least three distinct marked edges are incident to neither endpoint of e. There is a simple cycle through e and at least two of these marks.

Indeed fix one such mark f. If another such mark g has a common endpoint with f, delete that common endpoint. In the 2-connected remainder join the two other ends of f and g by a path through e, using disjoint links to the two ends of e by Menger. Restore f and g to close the cycle. For an independent triple use [Lovász's three-edge criterion, as restated by DeVos and Nurse in Theorem 1.2](https://www.journals.muni.cz/eurocomb/article/download/35582/31459/58972#page=2), also used in [the two-mark proof](two_mark_boundaries.md#a-body-behind-three-sites-away-from-the-ports). The only obstruction for independent edges is that the three form a cut. At most one g can do this with e and f. Otherwise two such cuts, each minimal by 3-edge-connectivity, have a nonempty two-edge cut as symmetric difference. At least one choice of g therefore works.

## 3. No internal cutvertex

Suppose \(F[U]\) is 2-connected. For an input contact of multiplicity one, add to \(F[U]\) one new vertex v adjacent to all distinct inner ends of the exterior edges. This graph is simple and 3-connected. If v is deleted, use 2-connectivity of \(F[U]\). If v survives the deletion of at most two sites, every surviving component inside U must reach v: a component missing v would be cut off from all three original contacts by those deletions in F.

Prescribe the edge from v to the inner end of the input incidence. At most two marks are incident with that inner end by the first hypothesis, and none meet v. Apply §2. The other edge at v on the resulting cycle has a different inner end. It represents an incidence to some **other** contact, since the prescribed one had multiplicity one. Open the cycle at v using these two real incidences.

For a repeated input, say x, retain x with its two different neighbors in U. Add a new site v adjacent to the inner ends of the edges from y and z, and add the marker \(xv\). The y and z inner ends must differ: otherwise deleting their common site and x would separate the surviving part of U from y and z in F. Thus this graph too is simple and 3-connected. When x and v survive they join one another and every remaining component of U reaches one of them by the original neighbor test. When one or both are deleted, the surviving part of U is connected, and a remaining one of x,v still has a neighbor there. Prescribe \(xv\), which has no incident interior mark, and apply §2. Remove this marker and restore the terminal represented by the other v edge. This gives the required passage from x without visiting any other contact internally.

## 4. With internal cutvertices

At each cutvertex h, every component of \(F[U]-h\) must see at least two different exterior contacts. Otherwise h and at most one further site would separate that component in F. Thus there are exactly two such components, each receiving exactly two exterior incidences to different contacts, and h itself has no exterior neighbor. There must be a repeated contact x and it occurs on both sides. The other two contacts occur on opposite sides.

In the block tree of \(F[U]\), including bridges, each end block uses two exterior incidences away from its cutvertex by the same argument. Thus there are just two end blocks and the tree is a path. An intervening block has no exterior incidence. It can have no vertex besides the two cutvertices because those two sites would separate its interior from the outside. Hence each intervening block is a bridge. Two such bridges in succession would meet at a site of degree only two in F. There is at most one intervening edge.

One end block B therefore contains at least eight marked edges, even if the intervening edge is marked. It is 2-connected since a bridge could hold only one mark. Let h be its joint towards the other end. Rename the single contacts so that B has the incidences from x and y, at inner sites a and b, and the far side has those from x and z. Neither a nor b is h. Moreover \(a\ne b\), since otherwise deleting a and h in F would disconnect the rest of B. Both h and b have at most two neighbors in B. For h this is the cut-side hypothesis and for b it is the unary-contact hypothesis. We impose no such degree bound on a, since x is repeated.

Add to B one vertex v adjacent exactly to \(h,a,b\). This is simple and 3-connected. If v is deleted use 2-connectivity of B. Otherwise each component surviving in B reaches v, since \(h,a,b\) are the only sites of B with possible incidences out of it in F. Prescribe \(vh\) and apply §2 to marks in B. Open at v. We get an h-to-a or h-to-b path in B with at least two marks.

* For h to b, join h through the other side to **either x or z**, and join b to y. Both \(xy\) and \(zy\) are therefore good pairs.
* For h to a, join h through the other side to z and a to x. Now \(zx\) is good. Prescribe \(vb\) in a second application of §2. This gives y an exit either through a to x or through h to z, providing the second good pair.

The far approaches to h use only the other component at h besides their initial contact and h. Thus they have no further meeting with the block. No simultaneous use of two copies of any passage is needed. This proves §1.

## 5. The common-vertex obstruction

Removing the degree condition at a forced unary entry is unsafe. Let \(F[U]\) be a wheel with hub u and 34 rim sites \(r_0,\ldots,r_{33}\) in cyclic order. Add a triangle xyz and just the joining edges \(xu,yr_1,zr_3\). This is simple and 3-connected since each side survives two deletions connected and a joining edge survives. Mark
\[
                              ur_2,ur_4,\ldots,ur_{32}.
\]
These are sixteen distinct internal edges with even their trivalent ends pairwise nonadjacent. A proper passage from x enters through u and can use at most one of the marks at u. The example concerns logical geometry only and is not claimed to have a dyadic-free physical realization.

The cut-side condition has a separate obstruction. Take a path \(r_0,\ldots,r_{33}\), a site h joined to every path vertex and one further site p joined to h. These form U. For the external triangle xyz add \(xr_{33},xp,yr_0,zp\). If h survives two deletions, all remaining U sites reach it and the matching \(xr_{33},yr_0,zp\) keeps the surviving triangle joined to it. If h is deleted, the graph without h is 2-connected: start at the cycle through the whole path and the edge \(xy\), then attach z to x and y and p to x and z. The unary entries at \(r_0,p\) have degree three. But h has 34 neighbors on one side of the cut. Mark \(hr_j\) for odd \(1\le j\le31\). From z a proper passage must begin \(z,p,h\). It too can use at most one mark.

[Finite controls](check_three_contact_marks.py) and [receipt](check_three_contact_marks.txt) verify both examples by enumerating proper passages. They also check 1,836 mark sets with contact placements on a punctured prism, and 303 systems with a high neighbor of a repeated entry using articulation, bridge and leaf attachments. The positive systems include cases with just two good pairs. These tests are separate from the written proof.
