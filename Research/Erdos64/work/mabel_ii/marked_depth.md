# Counting internal expensive edges by marked treedepth

1 January 2027 UTC. This is the weighted part of the order comparison in [expanded order](expanded_order.md). We first need a marked extension of the [two-terminal path lemma](third_depth.md#1-a-third-of-the-circumference).

## 1. A path through a prescribed set

In a finite graph F mark vertices in A. Put \(d(F)=0\) when there are no marks. For disconnected F take the maximum of d over the components. For connected F with marks put
\[
                           d(F)=1+\min_v d(F-v).
\]
Always restrict the marks to the surviving vertices. This is the height needed to delete all marks by recursive elimination, allowing unmarked vertices as intermediate choices. Deleting one vertex reduces d by at most one, and cannot increase it by restricting the deletion rule. In the following lemma paths have unit edge costs.

**Marked path lemma.** In a 2-connected F with distinct x,y and at least one mark outside them, some simple x,y path meets an internal mark and has length at least
\[
                           1+d(F-\{x,y\}).                                  \tag{1}
\]

Here is a proof by induction on the order. The argument for the underlying path bound is from [Briański et al.](https://arxiv.org/pdf/2211.11410#page=3) and [Segal and Verstraete](https://arxiv.org/pdf/2609.16083#page=4). For the unmarked version in any smaller 2-connected block, mark every vertex to get the ordinary treedepth estimate. For a single edge use the edge itself.

Take a component W attaining d in \(F-\{x,y\}\). In the connected graph on W and x, x is not a cutvertex, so belongs to a unique block B. Each component U outside this block in W attaches to a single vertex \(z\ne x\) of B. If some such component has a mark, take one maximizing d among these U. Then
\[
                    d(W)\le\operatorname{td}(B-x)+d(U)
\]
by removing the entire block except x and attaching the separate components under their respective sites. In B take an x,z path of length at least \(\operatorname{td}(B-x)\) by the ordinary estimate, using \(\operatorname{td}(B-x-z)\ge\operatorname{td}(B-x)-1\). The graph on U,z,y with zy inserted is 2-connected. Indeed U is a component after removing z and y in F, and every separated piece on one internal deletion would give a cutvertex of F. U touches both z and y. By induction use a z,y path of length \(1+d(U)\) or more meeting a mark internally. The auxiliary edge cannot be used. The two paths concatenate simply.

If instead all marks of W are in B, one has \(d(W)\le d(B-x)\). An elimination on \(B-x\) leaves no new connections between its surviving components through the unmarked parts, since each attaches at only one vertex. Take a vertex z of \(B-x\) with a path to y leaving B immediately, internally avoiding B. Such a path exists since \(F-x\) is connected. If z is marked, the ordinary x,z path bound suffices. Otherwise apply (1) in B to x,z, obtaining an internal mark and length at least \(1+d(B-x-z)\ge d(B-x)\). In either case append the outside path of length at least one. This includes the initial case of an edge B, where z itself must be marked. The proof closes the induction for all marks, including the all-vertex version.

## 2. Two weighted settings

In a finite simple 3-connected graph G assign positive integer lengths to the real edges. Use either of the following.

* Take a longest weighted simple cycle C of length b.
* Leave out one edge st of G, and take a longest weighted simple s,t path C of length P in \(G-st\). Site s is distinct from t. The edge st has no price.

In either case all real paths off C with distinct ends on C and no other C vertices have length at most the shorter distance on the cycle, or at most the forward distance between their ends on the line. This follows by replacing an arc or an interval in the respective maximum. In the line setting C together with st gives at least three old sites, so two deletions still leave a C site.

Let \(s_0\ge2\) and take any subset of the real edges of weight at least \(s_0\) with **both ends off C**. Subdivide each once, marking the new vertex and no others. In the resulting graph off C every component H has
\[
 \boxed{\quad
 h=d(H)\le
 \begin{cases}
  \max(3,\lfloor b/3\rfloor-r),&\text{cycle},\\
  \max(3,\lfloor(P+1)/2\rfloor-r),&\text{line},
 \end{cases}
 \qquad r=s_0-2 .\quad}                                                    \tag{2}
\]
A unit-cost path between C sites through an internal mark earns at least r additional units in the true lengths, since the two subdivision edges are replaced by the single old weighted edge.

A useful unmarked line bound is
\[
                 \operatorname{td}(G-C)\le\lfloor P/2\rfloor-1.              \tag{3}
\]
Here there is no subdivision. Apply the full [three-exit proof](third_depth.md#2-a-central-block-and-two-arms) with distances on the line. At a block of order at least three the two successive gaps among the chosen three sites total at least \(2(D+1)+2q\). In the ordinary matching case each long endpoint bonus counts at least once. For the unique long site with bonus q, its extra unit corrects the other bonus of \(q-1\), including \(q=1\). In the common-pair cases each gap earns at least q. At a bridge with disjoint label sets the four ordered labels give a span at least \(2h-1+4\), using one cross gap and two others of length at least two. Three labels with a common element in the two sets give span at least \(2(2h-1)\), and a third outside the common pair gives span at least \(2(h+1)\). A singleton has three labels at separation at least two. This proves (3).

## 3. Proof of the weighted estimate

Use \(h\ge4\). Deleting at most two sites of the subdivision graph cannot separate two surviving **old** vertices. For mixed deletions this uses the bridgelessness after deleting one vertex of G, and for two subdivision vertices it uses 3-edge-connectivity. In the line case restore st only for this connectivity observation. A set consisting entirely of new vertices could be isolated by a two-site deletion. Such a connected set is a singleton with neither of its neighbors on C.

As in [the block argument](third_depth.md#2-a-central-block-and-two-arms), orient the block tree of H using d in place of ordinary treedepth. At the resulting sink block B and each \(x\in B\), the component of \(H-x\) containing \(B-x\) has marked depth at least \(h-1\). Define \(\rho_x\) as the largest **marked** depth off B attached at x, with zero allowed. Put \(D=\operatorname{td}(B)\), the **ordinary** treedepth. Then
\[
                 h-1\le\operatorname{td}(B-x)+
                                       \max_{y\in B-x}\rho_y .             \tag{4}
\]
This uses full removal on \(B-x\). It never charges an unmarked attachment to a vertex absent from a partial elimination.

Whenever \(\rho_x>0\) one can reach **two** different C labels by exits from x, each of unit length at least \(1+\rho_x\) and containing an internal mark. In the auxiliary graph on a maximizing U attached at x, forbid any one C label z and replace the other C contacts by a new end adjacent also to x. This graph is 2-connected as in the unweighted argument. In detail, U must have a C contact other than z, since U with possible exterior neighbors only x,z could neither contain an old vertex nor be an isolated subdivision with a neighbor on C. For the internal deletion v, the same reasoning applies to a piece with only v,z as possible neighbors. Use (1) in that graph and expand the final edge. The mark gives the bonus r. Exits at separate sites used in one comparison have disjoint open parts.

If B is a bridge then (4) supplies two values of \(\rho\) at least \(h-2\). Choose different labels and go across the bridge, earning length at least \(2(h+r)-1\). This proves (2). Otherwise B contains at least three original sites, since the subdivision of a simple graph has no cycle on fewer original sites. There are three disjoint ordinary exits to C at three different block sites by Menger and the two-deletion observation.

If at most one \(\rho\) is positive, then \(d(B)\ge h-1\). Indeed remove that attachment site (or any one site when all are zero). The component toward the block has marked depth at least \(h-1\) and its off-block branches are unmarked and singly attached. Deleting the marks of the remaining block suffices there. For any two of the three ordinary exits, deletion of their two sites leaves marked depth in B at least \(h-3\ge1\). By (1) a path inside B has an internal mark and length at least \(h-2\). The two exit edges contribute at least two more. All three pair distances on C are therefore at least \(h+r\). Their sum is at most b on the cycle, and two successive distances sum to at most P on the line.

Finally suppose two or more \(\rho\)'s are positive, with second largest l. Then \(D+1+l\ge h\) by (4), using a largest site for x. Take exits at the two largest sites with extra length at least \(l+r\) each. Use the two-label selection in [the block proof](third_depth.md#3-the-block-with-at-least-three-sites), with the ordinary internal length \(D-1\). If a third site has a compatible label, every pair gets at least \(D+1+l+r\). If no such label works, the same two labels occur at both large sites, and an ordinary exit to a third label occurs at one of those two sites. Each distance to this third label still uses one of the large exits from the other site. This again gives three pair distances at least \(h+r\), proving (2).

The marked path argument is for subdivisions **away** from the maximizing curve. Subdivisions of edges into that curve would invalidate the single forbidden-label argument. Those edges are treated by a separate star bound.
