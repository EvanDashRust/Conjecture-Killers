# Dense systems of unit edges on paths have small highly connected subsystems

This is a graph lemma for short **rigid** connections. There is no ambient minimum degree, order test, host connectivity, or adjustable edge hypothesis.

Take vertex-disjoint paths called bins, each on at most B vertices, and matching edges of length one joining distinct bins, with all endpoints distinct. Use a simple graph J on the bins with one representative edge per occupied pair. Suppose the physical union contains no simple cycle of length a power of two at least four.

**Theorem.** For sufficiently large integer B, if \(e(J)\ge 2k |J|\), where \(k\ge2000\) is real and \(|J|>0\), then some induced logical subgraph F has
\[
                  n=|F|<B^{3000},\qquad \delta(F)>k.
\]
It is 101-connected. Moreover, if \(k/(\log(2B))^2\to\infty\), we can delete **any** set of bins having at most four neighbors in the deleted set at each surviving bin, and the remainder, if nonempty, is still 101-connected. The last assertion holds uniformly for all sufficiently large B under that growth condition.

Here and below the graph size in absolute-value bars counts vertices. Only the conclusion about the selected F is intended. There may be many such subsystems. The proof adapts [core routing](core_routing.md), including the reservoir method of [Ra Fangtang](https://hexagonmath.org/pdf/2612.07229v1) and the theta and residual-path arguments attributed there. The new point is to find a real unit edge with suitable flanks after exceptional bins have been lost. Logarithmic expansion of a dense logical graph suffices. Suppression of a path end as though it still provided a unit edge could give an incorrect price.

## Choosing F

Use \(f(s)=s/\log_2(2s)\). Among induced subgraphs of J of order \(n\ge400\) with
\[
                       e(F)\ge k(2(n-100)-f(n))
\]
take one of least order. This is possible by simplicity and the initial density, and \(n=400\) fails by simplicity. Deleting one vertex gives minimum degree greater than k, since \(f(n)-f(n-1)<1\). Write \(L=\lceil\log_2(2n)\rceil\).

For \(1\le x=|S|\le n/2\), put \(Y=N_F(S)\setminus S\), \(y=|Y|\). If \(y\le x/2\), then both \(x+y\) and \(n-x\) exceed 400 by minimum degree, and the two smaller induced subgraphs on \(S\cup Y\) and \(F-S\) give
\[
  2k(y-100)> k(f(x+y)+f(n-x)-f(n))\ge c k x/L^2.             \tag{1}
\]
The last inequality follows from monotonicity, \(f(n-x)\ge(n-x)/\log_2(2n)\), and \(n\ge2x\). Thus vertex expansion is \(\Omega(L^{-2})\). Also a cut of at most 100 sites is impossible, by applying (1) to a smaller component, which has more than 200 vertices by minimum degree.

For the extra robustness assertion assume \(n<B^{3000}\) as will be proved. Use a smaller component S after the specified deletions and at most 100 further vertex deletions. Now take Y to be just those further sites. Each site of S has at most four other missing neighbors. Both smaller subgraphs still have adequate size since \(x>k-104\) and \(x\le n/2\). The two subgraphs may miss up to \(4x\) edges, so (1) holds with \(4x\) added to the left. This is impossible when \(k/L^2\to\infty\). A nonempty remainder has minimum degree greater than \(k-4\), so the order convention for connectivity is satisfied.

## Reserves in a putative large F

Suppose \(n\ge B^{3000}\), put \(R=\max(B,L)\), and take B large, so \(n\ge R^{2000}\). All expansion estimates here are on logical vertices. From (1) the expansion is at least \(\nu=c_0/R^2\) for an absolute \(c_0>0\). After deleting at most \(R^{500}\) sites, pruning at most \(2/\nu\) times as many more gives expansion at least \(\nu/2\). Indeed repeatedly remove sets of at most half the current order violating this bound. While the union removed by pruning has at most half the initial order its boundary is charged to the original deletion and \(\nu/2\) times its own size. Each next removed set alone also has at most half the initial order and therefore size at most \(2/\nu\) times the total already missing. These polynomial bounds prevent crossing half. The same argument can be used again with the reduced parameter. All resulting diameters are \(O(R^3)\) by growing balls to more than half the order.

Make \(R^{240}\) disjoint candidates of \(R^{200}\) bins each by breadth-first prefixes in successive pruned graphs after deleting previous candidates. Each has a tree of diameter \(O(R^3)\) internally. Sample \(R^{110}\) candidates without replacement as reserves. For a fixed position condition on all others. After deleting those others and deterministic pruning, at most \(O(R^{312})\) additional bins are lost. Only \(O(R^{112})\) remaining candidates can lose half or more of their sites. The union bound over positions gives a choice in which each reserve keeps at least half its sites after deleting the others and pruning.

During routing forbid up to \(R^{130}\) further bins outside the reserves. From any given reserve reach all but \(O(R^{312})\) bins at logical distance \(O(R^3)\) without using another reserve or a forbidden bin. Indeed after the other reserves are deleted and pruned, the new pruning costs \(O(R^{132})\) further bins, leaving some of the designated reserve. Trim at the last visit to it. Thus any two reserves can be joined, without internal reserve visits, by intersecting these large sets and simplifying. The physical length of a connection is \(O(R^4)\), including any turn in a bin on the way. Each reserve tree lifts to an actual tree of diameter \(O(R^4)\) by retaining its bins and its tree edges.

## Protected bins and a physical theta

At each construction step delete **all** reserves and all previously used bins outside them, then prune. Call the remaining expander E and the deleted and pruned set Q. We have \(|Q|=O(R^{312})\). For any removal of at most three bins of E, all but a largest component of the remainder have total order at most \(s=C R^2\) for an absolute C. In fact any union of components of order at most half has this bound by expansion. If there were no component exceeding half, one could accumulate components of order at most s to exceed s and stay below half.

Call a bin protected if whenever it survives up to three deletions from E, it is in that large component. All but \(O(R^{321})\) bins of E are protected. To see this, a small component as above has a neighbor in Q by the connectivity of F. There are at most \(B|Q|\) possible sites adjacent to Q by matching privacy. At a given such site v, there are \(O((s+3)^3)\) connected sets of size at most s in E containing v and with at most three boundary sites. Start with v, repeatedly examine the first unclassified neighbor of the included set in a fixed order, and include or exclude it. Stop when no neighbor remains. For any desired set, connectedness discovers it and only boundary sites are excluded. A run is determined by the at most three exclusion indices in at most \(s+3\) steps. Multiply also by s for the union bound.

Among the edges on protected bins choose a unit edge uv such that at each end there are at least three protected neighbors' tips **before** its tip and at least three **after**. Here u,v denote bins. At most six edges per bin fail at that bin, whereas at least \(kn/2-o(n)\) edges have both bins protected, since the maximum degree is at most B. Choose four distinct protected neighbors, one on each side at u and v, avoiding u,v. This is possible even with common neighbors by first choosing both at u.

In \(E-\{u,v\}\) the two neighbors of u have two vertex-disjoint links in some order to the two neighbors of v. Deleting one more bin leaves at least one surviving protected bin on each side in the same component. Use Menger. These paths can have total logical length \(O(R^5)\) by the shortcut below. Lift them through their bins and use the appropriate edges and flanks at u,v. The two paths between the physical tips of uv are internally disjoint, including in u,v, and avoid the edge uv. Thus there is a physical theta with a unit branch, total cost \(O(R^6)\), and **each cycle** in it meets at least three different protected bins.

## Stems and lengths

For each of the three physical cycles separately, draw three disjoint tails from distinct fresh reserves to different protected bins of E outside the theta. Avoid previously forbidden bins and all theta bins, and forbid the bins of earlier tails of this triple. Use the reserve reachability proof, which loses only polynomially many choices. Each tail is a simple physical path of length \(O(R^4)\) with just its contact in a reserve. Consider the expansion of E with these three paths adjoined, using only their specified contacts inside the reserves.

Three vertex-disjoint paths from distinct cycle vertices to the three reserve contacts exist by Menger. Deleting at most two physical vertices spoils at most two E bins and at most two tails, with each tail including its protected final bin for this test (the three tail bin lists are disjoint). At least one protected cycle bin and the protected end of an intact tail remain linked by surviving whole bins. This also works if a tail has visited E earlier. Trim paths at the last cycle hit. Call the resulting paths stems. We require disjointness for just this **one** cycle at a time.

Here is the length check for both uses of Menger. Use the usual vertex-split unit-capacity flow network with a source and sink joined to the two terminal sets, permitting no entry into a start or exit from an end. Starting from zero, augment one unit at a time. Count the current support, all terminal sites, the excluded u,v in the logical test and all added tails in the physical test as exceptions. For \(O(R^b)\) exceptions, prune E away from all bins meeting them. There remain bins of diameter \(O(R^3)\) in their surviving logical graph, and the other bins number \(O(R^{b+2})\). The surviving part carries no flow. In a simple residual augmenting path replace the portion from the first to the last visit there by a shortest internal connection. The first node above an unused site entered there is an in-node and the last is an out-node. All required forward arcs are available. Exterior parts have length bounded by the number of split nodes over the exceptional complement, plus the two end nodes. Adding the short connection and dropping any loops gives a bound of
\[
       O(R^{b+2}+R^3)\ \text{ logically},\qquad
       O(R^{b+3}+R^4)\ \text{ physically}.
\]
All b used here are at most 12 before the last augmentation. Remove circulations after augmentations. The first link problem starts with bounded exceptions, so two augmentations cost \(O(R^5)\). The physical problem starts with \(O(R^6)\) exceptions, so three cost \(O(R^{15})\). This is the residual shortcut of [core routing](core_routing.md#short-physical-linkages), charging the whole bin when one of its sites is blocked.

## From unit length to a dyadic

For completeness, the last step is the signed theta calculation and assembly from [core routing](core_routing.md#two-kinds-of-adjustable-pieces). On a chosen cycle of length c let the three stems land at consecutive distances \(d_1,d_2,d_3\) around it. The signed changes \(c-2d_i\) sum to c. Each is the price difference of two actual routes between the same two reserve contacts, using two stems and the two respective arcs. The first two cycles containing uv have lengths summing to two plus the third cycle's length. Thus the signed sum of the nine changes, reversing the last three signs, is exactly two.

Build \(R^{100}\) such systems, using fresh reserves at each selection and excluding all used bins outside reserves, including alternatives. The three stem choices for different cycles in one system may overlap, since only one option from one cycle is ever used. We spend at most nine reserves and \(O(R^{15})\) other bins per system. There are \(O(R^{54})\) ordered arrays of the nine changes, each of magnitude \(O(R^6)\). Take at least \(R^{40}\) systems of the same type. In a group of nine distinct systems use one different entry of the array per system. By exchanging the base and alternate for the last three, switching the whole group gives a gain of exactly two. Every selected route uses only its two designated reserve contacts and private other sites.

Put \(M=R^{20}\) and take a power \(p\in[2M^3,4M^3]\). Between two fresh end reserves build three routes with different internal reserves and private interiors outside the end reserves. Give each route \(100M\) groups. Join its pieces serially by the short connections, using the unique tree paths within the intermediate reserves. At every new connection exclude all previous supports and all selected systems off the reserves, including the alternatives. The cost before padding, including a first connection out of the starting reserve, is \(O(M R^{15})=o(M^3)\). Continue through fresh padding reserves until the base route reaches \(p/2-30M\), then connect to the last end reserve. Each extension, including a tree turn, adds at least one and at most \(O(R^4)=o(M)\) edges. Thus each base route has price between \(p/2-30M\) and \(p/2-28M\). All padding and connections together spend \(O(M^3)\) reserves and \(O(M^3 R^4)\) other bins, within both budgets even counting the original systems. Contacts in one reserve can coincide, giving a single junction.

Color each route by the parity of its price plus its two contact depths in the two end trees. Choose two of the same color and join at the ends in the trees. Their base is one simple even cycle with positive deficit from p of at most \(60M\). Switch exactly half the deficit in groups, available independently from the \(200M\) groups. This is a simple physical cycle of length p, a contradiction. The large-order case is excluded, proving the theorem.

The proof uses the actual length one and the vertex order of disjoint edges in a bin. It makes no general assertion about weighted subdivisions. See [the application to distant unit edges](remote_unit.md).
