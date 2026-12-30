# Two excess incidences in the direct core

30 December 2026 UTC. This strengthens the [subcubic direct core](subcubic_pentagon_core.md) result. A single seam can be deleted asymmetrically, using an ordinary omission at one pentagon and a true degree deficit at the other. A prescribed-exclusion version of the matching argument is needed to keep the total deficit at one.

## Statement

Use the full triangle–pentagon assembly of [the signed comparison](pentagon_supplies.md), with at most one P contact per T. Write F for the direct P–P graph and K for its 2-core. For a component C of K put
\[
                         e(C)=\sum_{v\in C}(d_C(v)-3)_+ .
\]
If every component has \(e(C)\le1\), except possibly **one** component allowed \(e(C)\le2\), the assembly is excluded through \(N_3\). In particular this includes a connected direct core with a degree-five site or two arbitrarily placed degree-four sites, all other core degrees at most three.

Assume otherwise. The graph F is simple and dyadic-free by the direct P test. No nonempty subgraph of F can have minimum degree two and at most one bivalent. If needed join two disjoint copies by one bridge at their bivalents. The comparison uses at most \(2p\) vertices, where p is the total number of pentagons, strictly less than the host order.

## 1. Protecting one prescribed site in a matching

Here G is any subgraph of F of total excess at most one. We claim there is a matching of G covering all its vertices of degree at least three. Moreover if y is any specified site of degree at most two it can be left uncovered.

Remove y when specified and require a matching covering the indicated targets. By [Tutte's theorem](https://iuuk.mff.cuni.cz/~ipenev/KGLectureNotes.pdf#page=156) it suffices that for every X of the remaining vertices the number of odd components entirely of targets after removing X be at most \(|X|\). For the direct reduction, add a clique two vertices larger than the remaining graph and join it to every nontarget. The new order is even. Upon deleting X and some clique vertices, as long as a clique vertex survives, there is at most one other odd component in addition to the counted ones. This is paid for by a deleted clique vertex, or ruled out by parity if none was deleted. If the clique is wholly removed the bound is automatic. A perfect matching gives the required original matching.

For any counted component D let \(e_D\) denote the sum of the **G** excesses at its vertices. Its boundary in G has size at least \(3-e_D\). Indeed it has parity \(1+e_D\) by the original degree sum. Size zero is impossible by the comparison on F, and for \(e_D=0\) size one leaves a graph with one bivalent and all remaining sites cubic. Hence if there were \(c>|X|\) counted components, we would have
\[
       3(c-|X|)\le \sum_D e_D+\sum_{x\in X}(d_G(x)-3)_++d_G(y)
                    \le 3 ,
\]
where the final term on the left side of the last inequality is zero when no y was specified. All inequalities must be equalities. In particular y exists with degree two, every site of X has degree at least three, and **every** incidence from X or y goes to one of those counted components. Their union with X and y is now a subgraph with exactly one bivalent y and all other sites full. The comparison forbids this. The claim follows.

### Protecting a suitable neighbor at total excess three

There is a further case needed below. Let C be a connected component of K with total excess three. Choose a vertex x of largest degree, either four or five. There are at least two neighbors y of degree at most three. We claim that for **some** such y the graph \(G=C-xy\) has a matching protecting y and covering all vertices of G of degree at least three.

Suppose the matching fails for one candidate y. Apply the same argument in G where the total excess is now two. For the violating set X let U consist of X, y and all c counted components. Put \(B=|\partial_G U|\), let a count the edges internal to \(X\cup\{y\}\), let \(b_X=\sum_{u\in X}(3-d_G(u))_+\), and let \(e_U\) count the excess in G of the vertices in U. Subtracting the unused incidences from the earlier count gives
\[
              3(c-|X|)+B+2a+b_X\le e_U+d_G(y)\le4 .
\]
Indeed every boundary incidence of U must be at X or y. All vertices of U other than X and y have degree at least three within U. The total deficit of \(G[U]\) is at most \(3-d_G(y)+B+b_X\le2\). Since no subgraph can have deficit at most one, we must have equality throughout the deficit estimate, \(e_U=2,\ a=0\). A nonempty component cannot be isolated under this budget. A leaf is likewise impossible, since pruning it would leave total deficit at most one. Thus \(G[U]\) is connected, \(d_G(y)=2\), the two deficits are at y and one other vertex, and \(B+b_X=1\).

Now x is outside U. Otherwise restoring xy would leave a subgraph of F with just one deficit. All vertices of G of degree above three belong to U, so \(d_C(x)=4\) and U contains both of the other degree-four sites. In particular the claim holds at once when x had degree five.

If every candidate y fails, all neighbors of x lie in the same component of \(C-x\). Indeed the other two degree-four sites are together in every such U and each candidate y lies there too. Hence \(C-x\) is connected. Fix one other degree-four site z. For each failed y the set U contains z and y. It can contain at most one further neighbor of x, since \(B\le1\). Thus U is proper in \(C-x\), and connectivity there accounts for the one allowed boundary edge. It follows that U contains **only y** among the neighbors of x and is the side containing z of a bridge of \(C-x\).

The other sides of bridges in a connected graph rooted at z are nested or disjoint, as seen in any spanning tree. For two different failed neighbors the other sides each contain three of the four neighbors of x, but exclude different ones. They intersect without nesting, impossible. This proves the claim.

## 2. Omissions

On each ordinary component of K take this matching without any protected site. If the exceptional component has excess two, choose a site x of degree at least four and an incident core edge xy to a vertex of degree at most three. This is possible since at most two vertices have degree above three and F is simple. In that component first remove xy. The new graph G has excess at most one, and y has degree at most two. Take the matching from §1 protecting y. In particular x is matched.

Omit all the matching seams in the comparison and also xy when used. Count xy at y as its ordinary omission. At x it counts as a **missing incidence**, leaving the ordinary match as the omission used to choose the dimer. This means that at x the original socket for xy is included in its usual group when choosing the replacement, but no logical edge is attached there. Its physical position is still available for internal passages. In each ordinary component K and in the exceptional G after removing xy, the initial excess is at most one under the stated unconditional hypothesis. Hence after matching the remaining direct subgraph is a pseudoforest. Indeed every site has degree at most two except possibly one of degree three per component. The degree sum precludes two independent cycles in one connected component.

Orient each remaining tree component away from a root. In each unicyclic component orient the attached trees away from the cycle. Use [the path and cycle procedure](subcubic_pentagon_core.md#2-opening-the-cycles-that-use-a-single-end-of-a-dimer) on this remaining core. In detail, supply a negative contact at the head of every oriented seam. For a cycle with both contacts at the same dimer end at some site z, omit one further cycle seam away from z and aim both arms of the resulting path toward z. The endpoints need no negative contacts, and z can supply both. This also works at x if affected. If x has two ordinary omissions after this step, use the triangle replacement on the remaining three contacts including its one missing incidence. The only possible logical loss is still one. On every other cycle orient cyclically, choosing the incoming contact as center at any path replacement. Each visit then uses exactly two logical vertices. Orient all trees outside K away from their core attachment or from an arbitrary root.

The local pricing checks require only the incidences actually traversed. Every mixed dyadic lifts by [the signed proof](pentagon_supplies.md#1-a-local-certificate), since any mixed cycle uses at least two T sites. A dyadic with only P sites would project to a closed trail on an unopened direct cycle. Its length would be twice that cycle's length, impossible by the direct P test. Simplicity and the degree checks hold as before with at most one bivalent.

The matching lemma at excess three gives a conditional extension. If the exceptional component has excess three, use xy and a matching as in the last claim of §1. After the matching there are possibly **two** sites of degree three in the remaining graph, so one must additionally require a residual pseudoforest. For example, it suffices if the two sites belong to different residual components. This extra condition is not needed at excess two.

## 3. The second doubling stays within the correct order

Let t count all T sites. Every nonempty subgraph of F contains a site of degree at most two by comparison with \(N_3\). For \(p>0\) successive deletions thus give \(|E(F)|<2p\). There are \(5p-2|E(F)|>p\) P contacts to T, all at different T's. Hence \(t>p\), also true if \(p=0\). The logical graph J has at most three vertices per P and one per T. Consequently
\[
                      2|V(J)|\le6p+2t<5p+3t.
\]
If J has a bivalent, join two disjoint copies at that site by a bridge. Otherwise J itself suffices. Either gives a strictly smaller dyadic-free graph of minimum degree three. In particular the proof uses only the unrestricted \(N_3\) comparison, even in the case of the single missing incidence.
