# The hexagons glued at matched edges give a signed cactus

1 January 2027 UTC. This is a different configuration from the earlier [hexagon factor](../../astra63/hexagon_parallel.md), which had separate hexagons linked by a matching. Here the cells **overlap along matching edges**. We use them to bound the volume of regions where all available edges are covered by six-cycles and shorter cycles are absent. The final application in §7 is at arbitrary degrees and uses a transversal of the exceptional vertices and cycles. The two finite steps in the proof are checked by [the local verifier](radial_hex_check.py) and [receipt](radial_hex_check.txt).

## 1. Physical configurations

Use either of the following cells, with a specified matching of port edges.

* A hexagon has its three alternate edges as ports.
* A theta cell has \(k\ge3\) internally disjoint paths \(u-x_i-y_i-v\) of length three between its two anchor sites u,v. The k port edges are the \(x_i y_i\).

In a finite collection of cells require distinct cells to be disjoint or to meet exactly in one common port edge, including its two ends. Each port edge is shared by at most two cells. Extra edges in the ambient simple graph may be ignored. The **adjacency graph** Q has one vertex per cell and one ordinary edge per shared port. It is simple. An unused port need not meet any other cell.

In a dyadic-free ambient graph, every edge of Q lies in at most one simple cycle. Writing \(r_i\) for the number of ports in cell i and b for the total number of unused ports, the result includes
\[
                 b\ge \frac13\sum_i(r_i-2)+2c(Q),
              \qquad \sum_i |V(\text{cell }i)|\le24b .            \tag{1}
\]
These assertions do not require cubic degrees in the ambient graph. In particular a large tree of such hexagons has to pay for its many unused ports, even though the perimeters built by successively adding a hexagon to a tree can remain two modulo four.

## 2. A simple cycle and its two endpoint choices

Two-color each cell by its bipartition. On an edge of Q the two colorings on the common port either agree or disagree at both ends. Use sign zero for agreement and one for disagreement. Call a cycle of Q balanced when its sign sum is even.

On a simple Q cycle with n cells choose a route in each cell between its incoming and outgoing ports, using just one endpoint of each. At a common port join the chosen endpoints by its actual edge if different, or by identifying the one shared site if equal. In a hexagon take the direct one-edge route or the opposite three-edge route. Their two endpoints on each used port are opposite choices, and only the latter route meets the remaining port. In a theta cell one may take a route through u between the two x sites or through v between the two y sites. For mixed endpoints use a path of length five via the two anchors and a third arm.

In a hexagon give the two ports endpoint bits so the unit choice uses zero on both and the longer choice uses one on both. In a theta cell use zero at x and one at y. The corresponding costs at a cell, with incoming and outgoing bits i,j, are
\[
 \begin{array}{c|c|c}
      &\text{choices}&\text{internal cost}\\\hline
 \text{hexagon}& i=j &1+2i\\
 \text{theta}& i,j\text{ arbitrary}&2+3(i\mathbin{\rm xor}j).
 \end{array}
\]
On every shared port e used for a junction let \(b_e\in\{0,1\}\) indicate whether the two locally designated zero choices differ. Its cost is \(b_e\mathbin{\rm xor}j\mathbin{\rm xor}i'\), with \(i'\) the next cell's incoming bit. All totals have parity the sign sum, by summing the changes of local color along the internal routes and the junctions. In particular the all-zero choice has that parity.

These choices yield a genuine simple physical cycle provided two cells joined by a chord of the Q cycle never both visit that unused common port. For theta cells choose one fixed third arm when needed. Each internal route misses the unused endpoint of each occupied port, and only the specified common edge or single site joins successive routes. Additional contacts can arise only on chords. We will respect the restriction on all of them.

Choose a shortest balanced Q cycle if any exists. After interchanging colors at some cells, all its edges can be given sign zero. Every chord then has sign one by shortest choice. At \(n\ge5\) at most one chord occurs. Two chords with a common end would give a shorter balanced cycle by joining their other ends along the arc missing the common end, of length at most \(n-4\). For alternating endpoints the two cycles using both chords and complementary pairs of arcs have total length \(n+4\), so one is shorter. For nonalternating distinct endpoints, replace the two disjoint arcs between respective chord ends by their chords. Each such arc had at least two edges, again giving a shorter balanced cycle. Thus for \(n\ge5\) it suffices to forbid the detour at just one specified cell. In a hexagon this fixes both bits zero. In a theta cell it requires equality of the bits.

For \(n=3,4\), [the verifier](radial_hex_check.py) lists all choices of cell kinds and the n bits \(b_e\), keeping the 32 and 128 assignments, respectively, with even all-zero cost. Enumerate the two or four possibilities at each cell in the displayed table, disallowing detours at both ends of either possible chord when \(n=4\). In each case an admissible total is a power of two at least four. This exhausts these two small lengths.

## 3. A longer balanced cycle containing a theta cell

Write h,t for the hexagon and theta counts. Suppose first that \(h,t\ge1\). Hold the bit at each hexagon fixed. On a run of r theta cells between consecutive hexagons, including the run between the same hexagon and itself if \(h=1\), let q count mixed theta turns and j count crossings of the \(r+1\) intervening junctions. Its total cost is \(2r+3q+j\). The only constraint, besides \(0\le q\le r,\ 0\le j\le r+1\), is
\[
             q+j\equiv \epsilon\pmod 2 ,
\]
where \(\epsilon\) is the xor of the two fixed bits and all the junction bits on that run. Indeed choose the exact positions of the q changes and j crossings, then propagate the endpoint bit along the run. If one theta turn is forbidden to change, replace \(q\le r\) by \(q\le r-1\) on this run.

For \(r\ge1\), before the parity restriction \(3q+j\) covers every integer from 0 to \(4r+1\), by overlapping or adjacent translates. Thus the run supplies every second integer from \(2r+\epsilon\) to \(6r+\epsilon\). This holds also for \(r=0\) by the direct junction test. A forbidden change loses at most four from the upper endpoint and nothing from the lower. All intervals in this section have step two, and are used independently on consecutive cells.

If there is a chord with a hexagon at one end, forbid its detour at that end. A chord with two theta ends is handled by forbidding one mixed turn. In the latter case \(t\ge2\). With all hexagon bits zero let m be the total minimum. It is even by balance, and \(m\le2h+2t\). For fixed hexagon bits the available interval has width \(4t\), or at least \(4t-4\) with the theta prohibition. Now change the allowed hexagon bits to one, one at a time. A change increases the minimum by 0, 2 or 4 because it adds two and changes at most two run parity bits. For \(h=1\) the one run parity stays fixed. Each old interval has width at least four, so there are no gaps. With all bits changed the minimum would be \(m+2h\). A forbidden hexagon change loses at most four on that endpoint. Hence the attained interval extends from m to at least
\[
                         m+2h+4t-4\ge2m-2 .
\]
It hits a dyadic since m is even and at least four.

If \(h=0\), take at most \(t-1\) mixed turns, omitting any one forbidden position, and up to t crossings. Prescribe their positions and propagate as before. The only constraint is even parity of the sum of the two counts by balance. With \(t\ge5\) this realizes every even cost from \(2t\) to \(6t-4\). Again there is a dyadic.

## 4. A longer cycle made entirely of hexagons

Take the forbidden position to be 0, arbitrary if no chord occurs. Label the remaining cells \(1,\ldots,n-1\). Write \(b_i\) for the junction immediately after cell i in cyclic order. The initial even cost is \(m=n+\sum b_i\le2n\). If m is not dyadic let D be the next power and \(T=(D-m)/2\). Then \(1\le T\le n-2\). Indeed \(D\le2m-2\), and equality \(T=n-1\) would force \(m=2n\) and \(D=4n-2\), impossible.

Change all bits on the consecutive cells \(i+1,\ldots,j\) for \(0\le i<j\le n-1\). The gain in units of two is
\[
                          j-i+1-b_i-b_j .
\]
Gains add on blocks separated by at least one unchanged cell. At \(T=1\) two consecutive unequal junction bits suffice. If all bits are one, a block of length two suffices. If all are zero, m equals n and is even. Use a block of length \(n/2+1\), realizing \(2(n+2)=2D\).

Suppose \(2\le T\le n-2\) and no one block supplies T. At distance T the junction bits are equal. At distance \(T-1\) no pair of zeros is possible, and at distance \(T+1\) no pair of ones. These three tests force the prefix \(b_0,\ldots,b_{n-1-T}\) to alternate. For adjacent equal zeros use the later and the copy of the earlier T steps ahead. For adjacent equal ones use the earlier and the copy of the later. Thus \(b_0\ne b_1=b_{T+1}\). For \(n-T\ge3\) we also have \(b_2\ne b_{T+1}\). For \(n-T=2\), reverse the order around the fixed position if needed to have \(b_1=0\). This exchanges the first pair since the last pair is its T-shift. Then \(b_2=1\) by the distance \(T-1\) test against \(b_{T+1}\). In both cases the two blocks
\[
                               [1,1],\qquad[3,T+1]
\]
supply \(1+(T-1)\). This finishes the balanced-cycle exclusion.

Two simple cycles of Q with a common edge and distinct supports would contain a theta, by an excursion of one off the other between distinct contacts. Among the theta's three cycles at least one is balanced by parity. Thus Q is a cactus. Its rank r counts its edge-disjoint cycles. Since each has length at least three,
\[
      3r\le\sum_i\lfloor\deg_Q(i)/2\rfloor\le\sum_i(r_i-2) .
\]
Now \(b=\sum_i(r_i-2)-2r+2c(Q)\). The first assertion of (1) follows, and the second uses \(|V(\text{cell }i)|\le8(r_i-2)\).

## 5. The hexagon geometry of subcubic graphs

Let H be subcubic, dyadic-free, with no triangles or pentagons. Let Z include every vertex of degree below three and every vertex incident with an edge on no six-cycle of H. Write \(N^j_H(Z)\) for the vertices at distance at most j from Z. We prove
\[
               \boxed{|H|\le13|N_H^6(Z)|\le2470|Z|.}             \tag{2}
\]
The same proof works when H has additional components of low degree.

Two distinct six-cycles sharing an edge intersect in exactly a one-edge or three-edge path. Indeed take a maximal shared path. In the remaining two arcs an interior meeting would give two pairs of unequal paths, one from either end of the common path to the meeting. In each pair the paths start with different edges, so contain a cycle in their union. The summed lengths of all four paths would be at least twelve, impossible. Thus the remaining arcs have disjoint interiors. Their total length is at least six and cannot be eight. This proves the intersection claim.

In the three-edge case we have a theta with three arms of length three. A six-cycle cannot belong to two different such theta cells. Its opposite sites can have at most one additional three-edge path for a fixed pair by the cubic degree bound. An additional path is internally disjoint from the six-cycle by girth six. If two different opposite pairs have additional paths, these paths have disjoint interiors. A shared internal site would give, between two of the four ends, a path of length two or three through the new sites and one of length at most two along the hexagon, contradicting the girth. The two new paths together with the two edges between corresponding adjacent ends now give an octagon. This proves uniqueness. All the hexagons belonging to one such theta are its three pairs of arms. Every other six-cycle stands as an individual cell.

Every two sites, or any edge and any site, of a cell belong together to a six-cycle there. Two different cells meeting at a vertex must share an edge by the degree bound. A cell anchor of degree three cannot be shared. Any two of its incident edges occur on a single hexagon within that cell, so a further cell using a pair would give another theta on that hexagon, impossible by uniqueness. In all other cases the intersection of two cells is exactly one edge with its ends. Indeed a shared edge and any further site would occur together on two hexagons, making them members of the same theta. The only possible shared edges of a theta are therefore its three middle edges.

A **junction** is a site of three cells. Their pairs of incident edges are different and hence are the three pairs at the site. The three cells supply three six-cycles forming the following 13-site pattern. Use center 0 with neighbors \(1,2,3\) and add the three paths
\[
                 (1,4,5,6,2),\qquad (2,7,8,9,3),\qquad (3,10,11,12,1).
\]
The overlap assertion proves distinctness of the displayed sites. At least one of these sites is in Z. Here is the small finite verification.

Assume all are outside Z. At 5 use its missing edge on a further six-cycle. It must also use \(45\) or \(56\) there, and we may assume \(45\) by reflection. Keep the old edges and adjoin any simple path of five edges from 4 to 5 using a new last edge. At every step a new internal site can be any old unused site other than 5 or a fresh site with the next name. Reject degrees above three and cycles of lengths 3,4,5,8,16. [The literal list](radial_hex_check.py) leaves only
\[
                                4,13,8,9,14,5 .
\]
The site 6 now still needs a third edge on a six-cycle. Choose either of its present neighbors as the other cycle neighbor and adjoin the five-edge path from 6 to that neighbor with new first edge. The same list gives zero survivors. Across both stages there are 159 final path candidates after the degree checks. This test never restricts the order of H. All unknown incidences other than those used may be left out. In particular every junction lies within distance three of Z.

## 6. Counting the regular cells

Take all cells having every vertex farther than three from Z. At a degree-two site of any such cell the remaining incidence is on a further hexagon, which must share one of the two cell edges there. No third cell is present by the junction test. Thus the shared edges on an individual hexagon form an alternating perfect matching, while on a theta they are precisely the three middle edges. Every such edge touches just one further cell, which might not have been taken. Among the taken cells themselves all the hypotheses of §1 hold.

Every unused port of the taken collection meets a discarded cell. Since each cell has diameter at most three, both endpoints of that port lie within distance six of Z. The endpoints of all such ports are distinct. At a taken site a shared edge is unique by absence of a junction. Thus \(2b\le |N_H^6(Z)|\). Conversely every site farther than six from Z lies in a taken cell by the covering at that site and the diameter bound. This gives \(|H|\le|N_H^6(Z)|+24b\). The subcubic ball size at six is at most \(3\cdot2^6-2\), proving (2).

## 7. The arbitrary-degree region test

Now let G be any simple dyadic-free graph, and S a set of cubic vertices such that \(G[S]\) contains no triangle or pentagon. Require every edge **within S** to belong to some actual cycle in G of length three, five or six. Define \(T=\{v\in S:v\text{ has a neighbor outside S}\}\). Then
\[
                    |S|\le9958|T| .                              \tag{3}
\]
Indeed in \(H=G[S]\) take \(Z=N_H^2(T)\). At any site outside Z the whole star survives and a covering six-cycle cannot leave H, since it stays within distance three of that site in G. A covering triangle or pentagon would also stay inside H, which excludes both. Thus the covering at that site must be by six-cycles of H. By (2),
\[
                |S|\le13|N_H^8(T)|\le13(3\cdot2^8-2)|T| .
\]

At a true ordinary minimum, in a region U mark the exterior, every high site of U, and a vertex transversal in U of all its internal triangles, internal pentagons and internal edges on no triangle, pentagon or six-cycle of **G**. A nonempty set S whose closed neighborhood avoids the marks satisfies (3) with \(|T|\le3|\partial_G S|\), since every boundary neighbor is cubic. This gives a strict rate at \(1/29875\). The [finite boundary program](../../astra63/boundary_certificate.md#result) with sparsity parameter two yields a computable, unevaluated constant and cutoff charging the region by the number of those marks. Use the same comparison guard as [the earlier transversal](two_events.md#5-a-vertex-charge-at-every-weak-cut). In particular where triangles, pentagons and high sites are sparse in this sense, every weak side needs a linear matching of edges with no cycle of length at most six. This is a conditional regional test at arbitrary degree. The estimates do not assert that the three other exceptional types are sparse.

[The mixed-cell argument](radial_cells.md) removes the triangle and pentagon charges in §7. Its pure-cell step uses §§1–4 here, independently of the local junction test in §5.
