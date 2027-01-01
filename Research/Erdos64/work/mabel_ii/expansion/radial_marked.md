# A marked obstruction for graphs covered by triangles and pentagons

1 January 2027 UTC. This extends [the unmarked proof](radial_free_edges.md) to permit arbitrarily many bivalents at a common apex, with a different coefficient. We only need four small forbidden path lengths between marks. A finite part of the proof is reproducible by [this local enumeration](radial_marked_check.py), with [receipt](radial_marked_check.txt).

## 1. Statement

Let H be finite, simple and dyadic-free with independent high sites (degree at least four), no isolates, and every edge on a triangle or pentagon. Partition its bivalents into marks and z other bivalents. Suppose there is no simple path of length \(2,6,14,30\) between two distinct marks. Then
\[
                              \boxed{|H|\le400000z.}                \tag{1}
\]
The mark hypothesis holds when each mark has an edge to the same physical apex off H and that augmentation is dyadic-free. We do not require that the apex be of degree three or that H be connected. There is no comparison premise. For example such a graph without other bivalents cannot be made full by adjoining a single exterior vertex and just the indicated incidences, while maintaining dyadic exclusion. Internal high sites require care in applying the mark test (see §7).

## 2. Local pieces and the finite table

Use the actual pieces K of [the unmarked proof](radial_free_edges.md#2-graphs-made-entirely-of-triangles-and-pentagons), including any isolated triangle classes. Distinct pieces have disjoint edges. A shared site is high, and only the third edges of seams are outside the pieces. At a seam its center belongs to both pieces and its two other ends are cubic and do not belong to other pieces.

A K containing any of the z other bivalents is called damaged. They have total order at most \(13z\). Here are the checks on the possible unbounded templates of [the local lists](radial_five_classes.md#3-local-lists).

* With \(k\ge3\) returns on one shared path \(u-w-v\), all sites \(x_i,y_i\) on the returns are nonhigh by adjacency to u,v respectively. At most one of the \(x_i\) is marked and likewise at most one of the \(y_i\). At most two of these \(2k\) sites are covered by triangular edges, since either one return edge has an exterior triangle or there is just one chord joining returns. Thus at least \(2k-4\) are other bivalents and \(|K|\le2k+5\).
* With two shared paths let t be the total number of returns, as in §3 there. Without a chord at u, the t return neighbors of u are bivalent and at most one marked. With that chord, \(t=2\) and the middle sites of the two shared paths are bivalent and at most one marked. Thus \(|K|\le 2t+7\le13(t-1)\).
* The other K have at most nine sites. An isolated triangle class is necessarily damaged, since there can be at most one high site there and two marks on it are forbidden.

Each remaining K is either **clean** (no bivalents of H in it) or **marked**. Its contact set S is the set of all sites it shares with any other K, including damaged neighbors. At \(x\in S\) record the mask \(B_x\) of all lengths of paths in K from x to a mark of this piece. Write \(14\) for the set \(\{1,4\}\) in a mask, and similarly for other strings. Marked-piece masks have minimum at most three and maximum at least three. For different \(x,y\in S\), let P be the internal x,y price set of K with no seam third edge. The following is the finite table used below.

1. \(1\le |S|\le3\). For clean pieces \(|S|=3\), \(|K|\le7\), each P is an integer interval of minimum 2 or 3 and maximum at least twice its minimum. At most one pair per clean K has minimum three. For a marked piece every P has minimum 2 or 3, successive gaps at most two and maximum at least twice its minimum minus two.
2. Two undamaged pieces cannot have two or three contacts in common. At a common site of two marked pieces the masks must have no sum in \(\{2,6,14,30\}\). This last condition requires one from each side of one of the following two pairs of lists,
\[
 \begin{array}{c|c}
 \mathcal A=\{14,145,1456\}&\mathcal B=\{34,346\}\\
 \mathcal D=\{23\}&\mathcal E=\{1256\}.
 \end{array}
\]
In particular at most two marked pieces share a site. A contact of mask 23 is a seam center, and a contact of mask 1256 is not. If one transit in each of two marked pieces uses their shared contact, the sum of the two slacks \(\max P-2\min P\) is at least \(-2\).
3. Give masks in \(\mathcal A,\mathcal D\) value 1, masks in \(\mathcal B,\mathcal E\) value \(-1\) and all others zero. Whenever all the contact masks of a marked piece belong to these four lists or are \(234\), their summed value is at least one.

### Replaying the table

The [verifier](radial_marked_check.py) needs only the following three graphs, with strings denoting actual paths. Use \(012340\), or the union \(012,0342,0562\), or that union with chord 35. Up to reversal and relabeling these are all remaining templates, by the exclusions above. Place zero, one or two further triangles on different edges. In the second template at most one of those edges can be off path 012. In the third at most one triangle is added. These restrictions were proved in [the local lists](radial_five_classes.md#3-local-lists).

For each triangle either add its own fresh tip or declare which end is the seam center. Record the latter as shared and give the other end one extra incidence. That other end must become cubic and cannot be an end of another seam as its noncentral end. Enumerate all subsets S containing the required centers and no noncentral ends. High sites are precisely S and any site of current degree at least four. Every remaining degree-two site is a mark. Reject adjacent high sites, squares, octagons and prohibited paths inside this K. The retained counts are 140, 36 and 22 respectively. These rows are necessary local data. There is no need for every retained row to extend to a physical graph.

For two common contacts, test each pair of ordered turns. Their two menus cannot sum to 4 or 8, and the approaches from either common contact to marks avoiding the other cannot give a prohibited sum. The latter routes in different pieces then meet just at their common start. There is no surviving pair. With three common contacts use all ordered triples of pair prices avoiding the unused third site in each turn. In every matching of two such triples some corresponding pair sums to four or eight. There are just 57 ordered turn records and 29 ordered triples in these tests. These checks account for intersections before using the full masks at a single shared site. All local masks and price sets are obtained by listing simple paths. The verifier also tests the isolated clean node cases of §5.

## 3. Forbidden rings and distances

Form the bipartite graph of undamaged K and their shared labels S. A simple cycle in it will be called a ring. No ring has just clean pieces, or one marked piece, or two marked pieces consecutive on the ring. Indeed take a shortest such ring. A chord or an extra shared vertex between two pieces would shorten it to a ring of the same allowed forms, since any two marked pieces that both survive either keep their adjacency or are separated into different rings. If a chord ends at their shared label, one can use the ring on either side having only one marked piece. Consecutive pieces cannot meet twice by the table. Thus different chosen turns along the shortest ring are disjoint except for the intended consecutive labels. This step permits a turn to use a third high site without unintended contact.

There are at least three pieces in the ring, and at least one clean one. The clean interval absorbs every gap in the other menus, so the full sum from total minimum d to total maximum p occurs on simple cycles. By the table \(p\ge2d-2\). At \(d\ge3\) this hits a dyadic, since when d is not a power it exceeds the preceding power by at least one. This proves the ring exclusion.

Retain the clean pieces and their labels as a forest F. A marked piece cannot have contacts at two different labels of one component, by the one-mark ring test. Two marked pieces at different labels of a component cannot meet anywhere else, by the two-mark ring test. In particular a path in F joining two different leaf labels with marked attachments extends at both ends by any routes to marks in those attachments. Every such path using one transit in each indicated clean piece is physical and simple. The marked pieces are distinct, and the absence of other meetings also follows for nonconsecutive clean pieces by the forest property.

Suppose that the path uses k clean pieces.

* At \(k=2\) the possible total lengths include fourteen. At \(k=6\) they include thirty. Indeed each end mask has minimum at most three and maximum at least three, and every internal interval has minimum at most three and maximum at least four. The sum fills the interval between its extremes, since the internal width is at least \(2k\) and the masks lie between one and seven with no successive gap above four. The extremes straddle the stated values.
* At \(k=3\), if even one clean turn has minimum two, the same test hits fourteen. In particular if a first clean piece has **two** such leaf labels and its third label leads towards another leaf with marked attachment three pieces away, one of the two possible initial turns has minimum two. This is forbidden.

## 4. Counting every nonsingleton component of F

Here size of a component refers to the number of clean pieces. In a component of size at least two, call an original leaf label paid if it occurs in any damaged piece, and let b count these labels. Every other leaf label has a marked attachment by the definition of S. Remove the leaf labels, leaving a tree of clean pieces and labels of degree at least two. Put \(t,r,p\) for the numbers of clean sites of degrees 1,2,3 respectively in this tree, and \(H_0=\sum_{\rm labels}(\deg-2)\). Thus
\[
                             t=p+H_0+2 .
\]
A degree-one or degree-two clean node is good if all the leaf labels just removed there are unpaid. At most b nodes are not good among these degrees. A degree-one good node has two removed labels and a degree-two good node has one.

Call two clean nodes neighbors when they share a remaining label. Two good nodes cannot be neighbors by the \(k=2\) test. A good degree-one node and a different good node also cannot be joined through one intermediate clean node and two labels by \(k=3\).

For each good degree-one node choose a neighbor. Those neighbors are distinct by these same tests. At most b are not of degree three. Thus at least \(t-2b\) degree-three nodes are assigned a good degree-one neighbor in this way. Write g for the number so assigned. Then
\[
                         p-g\le2b,\quad H_0\le2b,\quad t-g\le2b .
\]
Every good degree-two node has a neighbor, necessarily either unassigned of degree three or one of the at most b nongood nodes. It cannot be next to an assigned node by the two short tests. At most one good degree-two node can use each of a neighbor's label incidences, again by \(k=2\). Thus \(r\le b+3(p-g)+2b\le9b\).

Suppress the remaining labels of degree two to ordinary edges and delete the branching labels, whose summed degrees are at most \(3H_0\). The graph induced on the g assigned nodes is a disjoint union of paths, since each node has already committed one of its incidences towards its assigned terminal. A path with at least four nodes would allow four consecutive ones, with a good terminal at each end. These give six clean pieces between two leaves with marked attachments, forbidden by §3. The two terminal connections cannot lie along the selected path, since every intermediate label used on the path had degree two.

Each path component of the assigned nodes leaves at least two incidences after the initial assignment and all internal edges are counted. The number of such incidences is at most
\[
             3(p-g)+2r+(t-g)+3H_0\le32b .
\]
The terms allow, respectively, unassigned degree-three neighbors, degree-two neighbors, unmatched degree-one neighbors and all lost branching labels. So \(g\le48b\), and the total number of clean pieces here is at most \(109b\). In particular these components cannot be supported with only marked attachments.

## 5. The isolated clean nodes

Pay also the isolated clean nodes with any label in a damaged piece. Together with §4, the number of paid clean nodes is at most \(110\cdot13z=1430z\), since a leaf label counted in §4 has only one clean incident node. Write Y for all high labels in damaged or paid clean pieces. Then \(|Y|\le4303z\).

Consider any other isolated clean piece. At each of its three labels choose one marked neighbor. The three neighbors are distinct and have no further intersections by §3. For every two labels, add the two endpoint masks to the price set of the turn in the clean piece. The result must avoid \(2,6,14,30\). With the flag on a label counting seams centered there in the **clean** piece, the [finite test](radial_marked_check.py) gives exactly the following possible ordered rows after sorting the pairs \((\text{flag},\text{mask})\). The test overestimates possibilities by allowing every mask at every position.
\[
 \begin{array}{ccc}
 (0,23)&(0,23)&(0,34)\\
 (0,34)&(0,34)&(1,34)\\
 (0,234)&(0,34)&(1,34)\\
 (0,23)&(0,34)&(1,34)\\
 (0,34)&(0,34)&(1,23)\\
 (0,34)&(0,34)&(1,234)
 \end{array}
\]
More precisely the first entry records the seam count for the particular label only. At each label there is just one incident marked piece. Indeed every listed mask contains three, and any other choice would also occur in a listed row, giving the prohibited sum six at the shared site. Thus the first row cannot occur. A mask 23 requires a seam partner at that label, and there is only the clean node with zero seam count there. All remaining rows have total mask value at most \(-1\).

## 6. Balancing at high sites

At a high contact outside Y with no clean incidence there must be at least two marked pieces. There are exactly two by the table, and their two masks give value zero in total. At the three labels of an unpaid isolated clean piece there is total value at most \(-1\) by §5. These triples of labels are disjoint. Thus the total value over all contacts of marked K is at most \(2|Y|-i\), where i counts unpaid isolated clean pieces. This allows up to two marked pieces even at a paid label.

At most \(2|Y|\) marked pieces touch Y. They contribute at least \(-6|Y|\) in total. All other marked pieces use only masks in the four lists or \(234\), by the classification at the other labels. Their value is therefore at least their number j, by §2. Hence \(j+i\le8|Y|\). Summing orders, allowing all repeated contacts, gives
\[
 |H|\le13z+7\cdot1430z+9(10|Y|)
               \le397293z .
\]
This proves (1).

## 7. Scope of the marks

For example, let G be a dyadic-free graph of minimum degree three with high sites independent, and x a vertex all of whose incident edges lie in no triangle or pentagon. Suppose every edge off x lies on a triangle or pentagon. Deleting x gives exactly the hypotheses on H with all its bivalents marked and \(z=0\). This is impossible by (1). More generally the order remaining in a graph with that coverage is linear in the number of other bivalents even if x has arbitrary degree.

In a proposed use with a vertex cover of the edges in no triangle or pentagon, a cover vertex can itself lie on a short cycle. If such sites stay in the tested graph, a path between marks might run through one of their closing sites. If those cover sites are deleted, new edges may cease to have short cycles. The mark test on every path in the **actual** H must be checked, including paths through high vertices. The proof above does not by itself remove this distinction.

[The label argument](radial_labels.md) resolves this issue for bivalents with a chosen external edge to an arbitrary set of actual labels. It preserves the pieces at all high sites, using successively enlarged terminal sets to make the projections valid.
