# Two repeated sides can be traversed simultaneously

**Finite routing lemma.** The graph statement here has no price, minimum-order or growth hypothesis. It supplies two free choices at a split in the [repeated-pair conclusion](folded_density.md). In particular its quantitative use does not select unrelated paths and then assume they are compatible.

## Three boundary sites

Let B be a finite simple 2-connected graph with three distinct specified sites s,t,u. Suppose adjoining a site r adjacent exactly to those three sites gives a 3-connected graph. Only B is used for paths. Fix the desired ends s,t. Either other pair can be used by renaming.

Take two disjoint nonempty open sides \(W_1,W_2\). They miss s,t,u, have no edges between them and have outside neighbors
\[
                       v_i,\ y,\ z \qquad(i=1,2)
\]
where the four sites \(v_1,v_2,y,z\) are distinct and off the open sides. Each \(v_i\) misses s,t,u. Each \(B_i=B[W_i\cup\{v_i\}]\) is connected. At y and z there is just one edge to each \(W_i\), at inward ends \(p_i,q_i\), respectively, which are different. The **same** y,z occur at both sides. Either or both of y,z may be among s,t,u.

There is a simple s,t path using both sides. More precisely there is a fixed routing in the exterior and a designated pair of distinct sites in each triple \(v_i,p_i,q_i\), such that **every independent choice** of a simple path for the designated pair inside each \(B_i\) gives a simple s,t path by this routing. The internal path in \(B_i\) may pass through its third site. In particular, for any private expansion of the logical edges into slots and any fixed choices on the exterior route, the actual s,t menu contains
\[
                          a+L_1+L_2                            \tag{1}
\]
with a fixed nonnegative integer a and the two full physical menus between the designated pairs. Include the used exit-slot prices in a. At least one child pair includes its entry \(v_i\).

## Proof

Link s,t disjointly to y,z in B, either pairing, using 2-connectivity. A common endpoint is matched trivially. Call these two paths the links. An initial portion of a link before the first visit to either \(v_i\) cannot visit a side interior. Indeed the other possible entrances are its final label and the other label, which is occupied. This also holds when that initial portion ends at \(v_i\).

* If both links meet entry sites, truncate each at its first entry. The entries are different. Neither label has been used because both links had a visit to an entry and hence neither is trivial. Connect the two entries via y, using the two \(v_i,p_i\) passages and their y exits.
* If exactly one link meets an entry, truncate it at the first one, say \(v_i\). Denote its former final label by y, exchanging names if necessary. Keep the other link to z. Join \(v_i\) to y by its own side and y to z by the other side. The unused \(v_j\) lies on neither retained link. In particular the y,z passage through \(B_j\) can use \(v_j\).

Suppose neither link meets an entry. In \(B-\{y,z\}\) test for a path from either link to either entry. If one exists take a shortest between the two sets, so it meets a link only at its start and only one entry at its end. It avoids the open sides since each now attaches only at one entry. Use the prefix of the link to this start and the connecting path to the entry. The omitted final label of this link is available. Finish as in the second case.

Otherwise each component of \(B-\{y,z\}\) containing an entry misses both s and t. If s or t is itself a label it was deleted. Every component of \(B-\{y,z\}\) must contain one of the surviving s,t,u by connectivity of the 3-connected graph after those two deletions. Thus both entries lie in the **same** component containing u. Join them there by a simple path. This path misses both links and cannot enter an open side since that would require reusing its entry. Keep both original links. Join y through the first side to \(v_1\), then use the connecting path and go from \(v_2\) through the second side to z.

In all cases the only common sites are the intended concatenations. When an entry is not an end of a chosen inside passage, the exterior avoids it altogether. The two inward exit sites lie in the open part and are never used by the exterior except as designated contacts. This proves the asserted freedom, including exact price lifting after expansion. The proof does not fix which pair within a child must be offered.

## Cost of the connections

Suppose every simple logical cycle of B has total maximum price at most L times its length, and write c for the logical circumference. The routing in (1) can use \(a\le6Lc\). Choose the initial two links in the union of two cycles, each containing a source and its assigned label. The two-link condition follows by keeping one assigned pair connected after any single deletion. Use trivial links at common ends and an arc avoiding a common end for the remaining pair. Thus the sum of maximum slot costs on the initial links is at most \(2Lc\).

In the first two cases just truncate. When joining an entry to a point of a link in the third case, the added path costs at most Lc. It is on a simple cycle using the unused link suffix to its former label and a passage from that label to the entry through the indicated child. In the last case the entry-to-entry connector closes via y through the two children. This too costs at most Lc for the connecting path. At most three exit slots are needed in any construction, each of cost at most Lc. Thus \(6Lc\) bounds the total even when taking slot maxima on the exterior of the chosen child turns. Here c is measured at the **parent**, with no bound deduced in terms of the children's circumferences alone.

## Why the third boundary site matters

With four possible boundary sites a split need not be usable twice. Take \(K_{2,4}\) with labels y,z on the first side and \(a_i\) on the other. Adjoin four disjoint triangles on \(v_i,p_i,q_i\), \(0\le i<4\), each with edges \(a_iv_i,yp_i,zq_i\). This graph is 2-connected, and adding one vertex adjacent to all four \(a_i\) makes it 3-connected. Indeed the resulting graph is \(K_{3,4}\) with added triangles, each linked by a matching to three different sites. Every surviving triangle component reaches a surviving attachment after two deletions. Take ends \(a_0,a_1\) and the two open sides \(\{p_i,q_i\}\) at \(i=2,3\). To use the sides at \(v_2,v_3\) one has to enter and leave each via y,z. This is impossible for a simple path. This is only a linkage control and can contain dyadics.

## Local replay

Run `python -B check_two_child_routes.py` for [the independent small-graph tests](check_two_child_routes.py) and [their output](check_two_child_routes.txt). The tests enumerate compatible through-pair choices with a direct path search and check the four-boundary example. The numerical conclusion is confined to these controls.
