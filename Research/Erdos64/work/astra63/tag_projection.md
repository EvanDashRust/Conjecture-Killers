# A sparse projection through rigid labels adjacent to a true near contact

Use the high clusters of [cluster labels](cluster_labels.md) in the bridge-only setting. Here is a further projection which needs no spacing estimate on repeated physical labels. The point version of [ui scales](ui_scales.md) is the input for arms offering a bounded cost unit change. As throughout, the density definition is in the number of original records, with one local choice per record.

Take two **different actual** rigid labels \(d_1,d_2\) in the cluster, with bare tree distance t between them including their one- or two-edge rigid incidences. Select any nonbare direct slot from a site u at bounded bare distance from this connecting path to a third actual label w in C. The slot is private from the tree and the approach. Require the maxima of these slots to be bounded. This follows from the nearby direct-pair test, using a rigid incidence. If w agrees with a designated rigid label, the alternative to that label via u already supplies a unit change at bounded difference of total root costs. The same bounded-difference test as in [failed depth projection](failed_depth_projection.md) then excludes a positive family. The tree includes the extra sites of all R leaves. Thus the choice is available, in particular, when \(d_1\) is the rigid end of an R leaf. In that case u is its last bare site before the actual label.

Write r for the bare distance from u to the \(d_1,d_2\) tree path. At \(r=0\), the projection of u can be any site strictly between those two leaves. If
\[
                 2^{v_2(t)}\mid s+r
\]
for some available actual slot price s such that \(s+r\) is a power of two, then the number of **distinct unordered pairs** \(d_1,d_2\) across these records is \(O_K(|C|)\), with K bounding the fixed geometry and slot prices. This bound does not count repetitions. For sibling leaves R,D the distance is five and for two R leaves six. Choose u at the last R site. Then \(r=0\) and its V slot has an actual power price at least four. Both cases satisfy the hypothesis.


## Proof

First retain one record per unordered rigid pair. Separate into the boundedly many types given by t, r, s and the ordered distances from u to the two leaves. Use the **same** s throughout one type. Form vertices \((d_i,w)\) on two sides indexed by i, with an edge for each record. The order of this graph is \(O_K(|C|)\). Indeed, on each side separately, take one representative per unordered actual pair \(d_i,w\). Its tree-to-u path and the true slot give a bounded-cost menu with a unit change. They miss C internally and have private interiors across records. The point projection for a simple graph with these small menus bounds the number of such pairs by \(O_K(|C|)\). Restoring orientations costs at most a factor two. The point test can double all actual lengths if applying its step-two version: every projected simple cycle has at least three original edges, so a doubled dyadic would be at least eight.

Every connected component of the tag graph uses a common w. A large enough average degree gives a minimum degree as large as any **specified fixed threshold** in a nonempty subgraph. There choose a path of an odd prescribed length k and one additional edge at each end. Take all vertices along the extended path with different actual d sites. This is possible since each actual rigid pair was used once, so a previously used actual site excludes at most one neighbor at each step. The original k-edge path goes between opposite sides.

Lift those k edges by the t-edge passages between their rigid labels. At the two ends use the two extra records, going between the endpoint d and w via u and the actual price s. One endpoint is a first label and the other a second. The sum of their distances to u is \(t+2r\). Thus the simple physical cycle has price
\[
                           (k+1)t+2(s+r).
\]
Its simplicity uses the absence of all other C sites on each lifted segment, including w on the internal t-edge segments. Selected records are private outside C. No P segment is used.


Choose \(k=2a-1\) where \(a\ge1\) solves \(at+s+r=2^j\). Such a fixed j exists by taking the exponent of \(s+r\) and increasing by a large multiple of the order of two modulo the odd part of t. The powers remain congruent on the odd part, and both vanish modulo the two-part. This is a contradiction, proving the count. More generally it is enough for **some** \(s+r\) to be congruent modulo t to an arbitrarily large power; no divisibility alone is claimed for a nonpower.

When at least one of \(d_1,d_2\) is off P, this projection together with the helper argument excludes a positive family with such a pair. Indeed the additional price key t ranges over a bounded set and discarding all repeated keys leaves only \(O_K(|C|)\) records. Distinct labels of two sibling leaves with an R among them must therefore both be on P, up to negligible exceptions.


## More endpoint residues

In the same proof let \(h_i\) be the distance to u from rigid label i. For any two actual prices \(s_1,s_2\) of the slot, common across a type after fixed-cost thinning, the following more general tests suffice:
\[
\begin{split}
  &s_1+s_2+2r \pmod {2t},\\
  &s_1+s_2+2h_1\pmod {2t},\\
  &s_1+s_2+2h_2\pmod {2t}.
\end{split}
\]
If any one displayed residue occurs for arbitrarily high dyadics, the same sparsity holds. Use odd path length for the first and even path length for the other two. In the even case prescribe the side of the first tag. End prices are used on different extra records. In particular a power \(s+r\) suffices as above; for a V on the connecting path its two-lead version supplies \(s\ge4\) a power, so the count holds whenever \(8\nmid t\).

One may test a bounded off-tree decoration of the **same** third actual contact w in place of V when both paths from the rigid terminals to w have a unit change within bounded actual prices, and their two absolute lengths, one on each side, are assigned explicit bounded options. The analogous residues are then the sum of the two selected costs plus t in the odd case or just their sum in the even case. The paths in different tests need only be individually realizable inside their indicated records. No power property is used for this variant other than the final residue check.
