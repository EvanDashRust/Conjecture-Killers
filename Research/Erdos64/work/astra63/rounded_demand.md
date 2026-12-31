# The first possible failure of a rounded degree bound

31 December 2026 UTC. A separate extremal approach to the finite obstruction. The proposed universal inequality is **open** in this work. The statements about a smallest violation below are finite deductions without asymptotic qualifications.

## 1. Comparison class

Write
\[
       c(G)=\sum_{v\in G}\left(2-\left\lceil d_G(v)/2\right\rceil\right)
            =2n-m-o/2
\]
for a graph of order n, size m and o odd vertices. On a connected graph this equals \(2+M-2r\) for \(M=\sum_v\lfloor d_G(v)/2\rfloor\) and cycle rank r, unrelated to a logical opening. The question is whether every finite simple dyadic-free graph of order at least three satisfies
\[
                               c(G)\ge3.                          \tag{1}
\]
It would imply Erdős–Gyárfás and exclude even minimum degree two with at most two bivalents. Indeed a bivalent contributes one, degrees three and four contribute zero, and higher degrees give a negative contribution. A triangle gives equality. A triangle with a two-edge attachment to each of its three vertices from one new common site also gives equality and has cycle lengths 3, 5 and 6. The [higher-density examples](density_failure.md) refute the simpler unrounded density test. No reverse transfer from an arbitrary failure of (1) to a true counterexample has been made.

Suppose (1) fails. Let P be the least order at which it fails in a dyadic-free graph, and take G at that order with as few edges as possible among failures. Then \(P\le N_2\) for the two-bivalent minimum, allowing infinity, so \(P\le N\) for the one-defect minimum. A floor on \(N_2\) does not give a floor on P.

A forest of order at least three has \(c\ge n/2+1>2\). A component on one or two vertices contributes at least two. A triangle has c equal to three. Thus \(P\ge4\) and G is connected. It has minimum degree at least two since dropping a leaf cannot increase c. It is 2-connected. Otherwise split it at a cut vertex into two connected graphs, each of order at least three by minimum degree. At their common vertex the rule for their union is
\[
                    c=c_1+c_2-2+[d_1,d_2\text{ both odd}],
\]
which gives at least four. A sole circuit is not a failure.

Deleting one edge raises c by exactly the number of its odd endpoints before deletion. Hence no two even vertices in G are adjacent, and \(c(G)\ge1\) by edge minimality. Some bivalent exists since otherwise all contributions are nonpositive. Applying edge minimality at one of its edges yields
\[
                    c(G)=2,\qquad
   \#\{d_v=2\}=2+\sum_{d_v\ge5}\lfloor(d_v-3)/2\rfloor .          \tag{2}
\]
In particular \(M=2r\). The equality \(c=2\) is for this minimum-edge choice. It is not a license to forbid a denser graph at the same order.

## 2. Real powers after one identification

For any distinct vertices x,y in G put \(a=[xy\in E]\) and \(h=|N(x)\cap N(y)|\le1\), by exclusion of squares. Identify x and y, dropping the loop and one edge of a duplicate pair if needed. Write J for the resulting simple graph, and let b equal one when \(h=1\) and the common neighbor has odd degree, zero otherwise. Then
\[
 c(J)-c(G)=-2+a+b+
 \left\lceil d_x/2\right\rceil+\left\lceil d_y/2\right\rceil
                 -\left\lceil (d_x+d_y-h)/2\right\rceil .         \tag{3}
\]
Indeed the merged degree is \(d_x+d_y-2a-h\). The last three terms total one exactly for two odd ends at \(h=0\), and for at least one odd end at \(h=1\). Otherwise they total zero.

If \(c(J)\le2\), then even after deleting an arbitrary set of edges of J of total cost at most \(2-c(J)\), measured by the change in c in J, a dyadic is forced by the order P comparison. This uses \(P-1\ge3\), irrespective of losses of connectivity or degree. Such a cycle must meet the merged vertex. Its two incidences must be exclusive to different original ends: if both could use the same end they would lift to an old dyadic. In particular neither can be a doubled incidence at the common neighbor. Opening gives a simple **x,y path of length at least four which is a power of two**, avoiding the old edges whose images were deleted. Thus:

* Every **nonadjacent** pair has such a path, including a pair already having a common neighbor. At an adjacent pair the same is true except possibly when their edge lies in a triangle and the opposite vertex is odd.
* At a nonadjacent pair with no common neighbor and at least one even end, \(c(J)=0\). Such a path survives deletion of **any one** old edge. At two odd ends without adjacency or common neighbor it survives any one edge whose image has an even end. These deletions are tested separately.
* Every edge outside triangles lies on an actual cycle of length \(D+1\) for some power \(D\ge4\). The same holds opposite an even corner in a triangle.

The length-two route at a common neighbor has not been used as a substitute for a cycle in a simple graph.

## 3. A family of tight smaller graphs

For each bivalent v of G, the connected \(H=G-v\) has minimum degree at least two and \(c(H)=3\). The two neighbor degrees were odd and are now even. H is 2-connected, by the cut-vertex calculation in §1, since two connected pieces of order at least three would each cost at least three.

More generally let H be any dyadic-free graph of order \(3\le |H|<P\) with \(c(H)=3\). Each pair of nonadjacent vertices of H having at least one even end has a simple path in H of length \(D-1\). Add their edge, making c at most two. If both ends were even this gives c equal to one and still forces such a path after deleting any old edge whose image now has at least one even end. Also, at two even vertices, even adjacent ones, there is a simple path of length \(D-2\) when \(|H|+1<P\): insert a two-edge path, raising c by one for the new vertex and lowering it by two at the ends. Here and below D can vary. In particular this last comparison is **not** available in H obtained just by deleting v, precisely where the original neighbor pair misses \(D-2\).

If such H is connected and has at least one cycle, it is a single 2-connected block with possibly leaves at **distinct** vertices. In fact two cyclic blocks would cost at least four by §1, using the block tree with bridges of cost two, and the join corrections are nonnegative. Any leaf costs zero net only if its neighbor had odd degree before leaf deletion. Thus two leaves cannot attach to the same site. Also at most one off-block edge is possible in any pendant tree: at its deepest branching node two leaves would attach there, and a leaf next to a bivalent would lose one net on removal. Leaf neighbors on the block are even in the block. The cyclic block itself has c equal to three.

## 4. Every two-vertex cut has exact prices in the degree count

Suppose \(G-\{x,y\}\) has at least two components. Partition these components into two nonempty groups. Restore both sites to each group, assigning a possible edge xy to just one. Both shores have order between three and \(P-1\), so both have c at least three. At either shared site the union correction is minus two plus one if both shore degrees there are odd. By (2) **both shores have c exactly three and neither shared site is odd in both shores**. This works for every partition. Each component reaches both x and y by 2-connectivity. Thus each individual shore is connected, and in the cyclic case the only possible leaves of a shore are its two designated contacts.

In particular:

* With the edge xy present there are exactly two components after the deletion. Indeed for any nonempty proper group, with both contacts restored, adding the direct edge preserves the value three, so both site degrees before that addition are odd. The union of two single components would have even degrees there, excluding three or more.
* Without the edge there are at most three components. With three, one of x,y is odd in **all three** single-component shores and the other in at most one. In fact, if there are at least three, let \(A_i\subseteq\{x,y\}\) consist of the sites odd in shore i. Combining any two gives a proper shore of value three. Thus \(|A_i\cap A_j|=1\). On a two-element ground set such subsets must have a common member, and at most one can contain the other member. The union of a pair now has odd-site set \(A_i\triangle A_j\), disjoint from any third \(A_k\). Combining these would give value two, ruling out a fourth component.

Acyclic shores in this argument are just two-edge paths: their only possible leaves are the two contacts, and a path has value c equal to its order. Thus this decision treats a bivalent and a nontrivial two-terminal side in the same accounting. In a cyclic shore with contacts both even, the \(D-2\) test of §3 applies whenever the other side has at least two internal sites.

There is a direct price test on **any two** tight graphs of smaller order. Suppose they have c equal to three each and two designated different sites apiece. Pair their respective sites with at least one even end in each pairing, counting degrees before gluing. Require that at most one of the inputs has a direct edge between its sites, and that the sum of orders less two is at least three and strictly less than P. Identify each pair. The result is simple and its c is two, by the same arithmetic. Every forced dyadic must use one true through passage of each input, so the sum of the two actual price sets meets the dyadics. This does not hold by this reasoning at total order P, where such a sum can be the exact remaining obstruction.

## 5. What the comparison does and does not buy

At this minimum \(2r=M\) suffices for both [the lower window](third_window.md#1-finite-theorem) and [the strict upper one](upper_window.md#1-finite-inequality-and-strict-endpoint). For the lower one, if the window were absent a nonempty family of rounded score at least r would give \(2r\le M-1\). For the upper use the equality case with the fixed edge of a bivalent. This works with any number of bivalents because (2) supplies one. A cycle of either kind still need not be dyadic.

The numerical criterion is attractive because identifications and edge deletions can cost less than the number of damaged sites. But a proof of these restrictions does not show that every such configuration is impossible. In particular, a first violation of (1) could have many bivalents balanced by high vertices. We have not treated it as a one-defect minimum. See [the finite controls](check_rounded_demand.py) and [output](check_rounded_demand.txt) for the accounting checks and [the tree experiments](degree_forests.md) for a related stronger sufficient test.
