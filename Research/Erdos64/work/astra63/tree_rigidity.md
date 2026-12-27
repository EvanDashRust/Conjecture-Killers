# Exact obstruction to a smaller replacement at a tree of the one-defect minimum

This addresses a specific possible descent in [the one-defect reduction](terminal_comparison.md). A comparison at the missing terminal price cannot be obtained merely by making a uniformly shorter patch around the removed vertex, even when the patch is allowed to include an arbitrary tree of its neighbors. The obstruction already uses tests involving a single passage. The argument also locates the extra information that a successful comparison must use.

All graphs are finite simple undirected. A dyadic is \(4,8,16,\ldots\). A one-defect graph is nonempty, with minimum degree at least two and at most one vertex of degree two. Write \(N\) for the least order of a dyadic-free one-defect graph, allowing infinity. No two-defect or rank minimum is used.

## Labels and the one-passage condition

Use distinct labels for the outside ends of a patch. In the old patch \(T\) the labels are exactly its leaves and all other sites are interior. The patch is a tree with at least two leaves. It is joined to an exterior \(X\) at the labels alone. A replacement \(F\) may be disconnected, may have arbitrary internal degrees and may omit labels. There is no upper bound on the number of new incidences at one retained label. A direct connection of two labels is permitted. Interior sites of F are disjoint from X. A label with no incidence in F counts as omitted. For a connected pair of retained labels \(a,b\), require
\[
      \text{every simple }a,b\text{ path in F has length }d_T(a,b).
      \tag{1}
\]

Condition (1) is necessary even if a rule need only preserve **dyadic avoidance** over every cycle exterior, with no prescription of a lifted pairing or length. Indeed let a violating path have length h. Put \(a,b\) consecutively among the labels in circular order. Give their interval length \(D-h\) for a power D much larger than the two patch orders. Complete the cycle by giving each remaining interval length \(3P\) with P a fresh power greater than the sum of all previous interval lengths and both patch orders. All intervals have fresh interiors. In particular both gluings are simple.

The new graph has the D-cycle. In the old graph any cycle using a long interval takes that whole interval, and its length is strictly between \(2P\) and \(4P\) for the largest such interval used. The only possible other cycle in the old graph has length \(D-h+d_T(a,b)\), strictly between \(D/2\) and \(2D\) and different from D. Thus the old graph is dyadic-free. It is 2-connected since each component cut off from a tree vertex has a label on the cycle, and removal of one label leaves the rest connected. All labels have degree three in it. The other exterior sites can be bivalent. This last qualification is important. The test concerns an exterior-independent rule, and does not by itself refute rules using the actual minimum degree on the exterior.

## Every smaller trivalent-tree replacement shortens a distance

**Unconditional.** Let the old patch be a forest of one or more trees, each with at least three labels as its leaves. The old interior degrees are three except possibly one bivalent over the entire forest. Put distance infinity between different trees. In F count the cost
\[
             c(F)=\#\{\text{omitted labels}\}
                    +\#\{\text{bivalent interior sites}\},
\]
require all interior degrees at least two and let \(c(F)\le1\). There is no upper degree bound on F, nor any restriction on cycles in F. If F has fewer interior sites than the old forest, then
\[
                       d_F(i,j)<d_T(i,j)
\]
for two labels. In particular an exterior that penalizes only **shorter** single passages is sufficient to defeat every smaller replacement of this kind. This conclusion has no N test, even for a very large tree. It allows components with no contacts or only one contact.

**Proof.** Suppose no distance is shorter. Take any connected component C of F meeting a set J of at least two labels. These labels must be in one old tree. Let S be their minimal subtree there. The identity on J is distance-nonincreasing from C to S. Extend this map, one site at a time, to the vertices of C while retaining this inequality on all assigned pairs. For a new site x, use the balls of S centered at the assigned images of v with radii \(d_C(x,v)\). They intersect pairwise by the triangle inequality in C and the inequality for the partial map. These pairwise intersections contain vertices because the radii are integers. The balls are connected. To check common intersection, root S and choose among the balls one whose top vertex, nearest the root, is deepest. This top belongs to every other ball, by following the root path to an intersection site of those two balls. This proves the extension.

Adjacent vertices map to the same site or to neighbors. The image is therefore connected and contains J, so it covers S. In particular C has at least as many interior vertices as S. At equality the map is bijective. Then every edge goes to an edge, and a connected spanning subgraph of a tree is the tree itself. Thus equality forces C to be S even if F had been permitted to use high degrees and multiple incidences at a label.

If J is the whole label set of the old tree, we have paid for all its interior sites. Set all such whole trees aside. For any other component C with \(|J|\ge2\), S has a bivalent interior site, since a branch of the old tree toward a missing label is omitted at a site of S of degree at least two. By the degree sum a tree with l leaves and r bivalent interior sites, all other interior degrees three, has \(l-2+r\) interior sites. Hence C has at least \(|J|-1\) interior sites, and equality uses an interior bivalent by the bijection. A component with just one retained label has at least one interior site. An omitted label pays one unit of the budget.

If any old trees remain, let k be their total number of labels, a their number of trees and b their number of old bivalents. We counted at least \(k-1\) interior sites of F for these labels. This is at least \(k-2a+b\), their old interior count. Components without labels only increase the new order. This proves the claim.

For a single old tree of all cubic interior degrees, the count even permits a budget of two in this argument. More generally, if none of the a remaining trees is represented whole, the order shortfall on these trees is at most \(c(F)-2a+b\). The assertion about distance shortening concerns actual fixed contacts, without demanding a simultaneous system of disjoint paths.

## Additional structure under exact distances and the small-order test

Assume that F is dyadic-free, that every interior site has degree at least two with at most one bivalent, and that F has fewer than N sites **including its labels**. Only the absence of a one-defect subgraph of F is needed instead of this last order bound. Assume (1).

Delete the components with only one label and trim the others to their paths between distinct labels. Denote the resulting graph by U. Then

* each component of U is a tree with at least two labels, isomorphic fixing the labels to the minimal subtree of T on that label set,
* the number of bivalent interior sites in U plus the number of labels lost in trimming is at most the original number of interior bivalents of F.

Here and below labels absent from F in the first place are not counted as lost in trimming.

**Pruning.** A component with no label would already be a one-defect graph. A component with just one label must contain an interior bivalent, since otherwise either the label has degree at least two or deleting it when it is a leaf leaves a one-defect graph. It therefore costs one unit to omit the component. In a component with at least two labels, the union of interlabel paths has interior degrees at least two. Each discarded part is attached at just one site. For example, append a fresh leaf at each label, take the minimal subtree of the block and cutvertex tree joining those pendant label blocks, restore each block in full, then remove the fresh leaves. The old labels need not have been leaves. In a nonbridge block every edge lies on a simple route between any two distinct entrance sites. This follows by subdividing that edge and using two disjoint paths from the subdivision site to the two entrances, then concatenating.

A discarded connected part must contain an interior bivalent off its attachment. Otherwise, if the attachment has at least two incidences into the part, the part with the attachment is a one-defect graph. If it has just one, omit the attachment and the part alone is such a graph. These comparisons are entirely in F and have order below N. Thus pruning can pay for every newly bivalent site at an attachment. This proves the budget.

**Blocks.** Suppose a nonbridge block remains in U. Its contacts are the sites of that block with incident branches toward labels and any labels in the block itself. There are at least two. Every pair of contacts has just one possible path length within the block, by extending to two fixed labels and applying (1). There cannot be three contacts \(x,y,z\). Take a cycle through \(x,y\). Its two arcs have equal lengths, so x and y are antipodal. If z is on this cycle it cannot also be antipodal to x. If z is off it, take a path from z to its first hit u of the cycle. For any contact on the cycle different from u, the two arcs from u to that contact must be equal by the same extension. If u differs from both x and y this is impossible. To exclude \(u=x\) or \(u=y\) as well, use two paths from z to two different hits, disjoint except at z. Such paths exist by 2-connectivity. If the hits are precisely x and y, the path from z directly to x has the same length as the path via y and either half-cycle, and the reflected equality also holds. The positive half-cycle length makes these two equalities incompatible.

With just two contacts x and y, every simple x,y path in the block is shortest. Each edge lies on one, so distances from x give levels with all edges between consecutive levels. Orient toward increasing level. There are at least two edges out of x and each vertex except y has an outgoing edge. Consider the first level containing a site v with two predecessors u,w. Such a level exists at latest at y. The two predecessors are not x and each has only one incoming edge. Neither has another outgoing edge. Otherwise follow a shortest path from x through the other predecessor to v, step backwards to the chosen predecessor, use its other outgoing edge and continue forward to y. This path is simple by the levels, but is longer than shortest. Thus u,w are two bivalent noncontacts, impossible by the budget. This elementary equal-path argument is related to [the separated-port calculation](separated_port_mean.md).

**Metric reconstruction.** Each component is now a tree with its labels as its leaves. Indeed a label on the path between two others would make a triangle inequality an equality, impossible for three distinct leaves of T. Its leaf distances determine it even when bivalents are allowed. To see this, place each point v on a leaf-to-leaf path a,b by its distance from a. For any other leaf c, its projection onto this path has a-coordinate
\[
                  \frac{d(a,b)+d(a,c)-d(b,c)}2.
\]
The distance from v to c follows from this coordinate and the distance of c to the path. Distances to all leaves uniquely distinguish points of the minimal subtree, by extending a path from one point away from the other. Thus this placement also agrees for points on more than one chosen path. It is an isomorphism onto the union of those paths, as claimed.

## Consequences for actual descents

Suppose \(T\cup X=H\) attains N, and \(F\cup X\) is to have smaller order with the required degrees. Assume every label has degree at least two in X. This holds if each exterior contact was cubic or higher with a single incidence into T. No degree bound or trivalence is imposed on T. Merely satisfying (1) and being internally dyadic-free is impossible.

Indeed the trimmed replacement \(U\cup X\) still has the required degrees. Removing a singleton component can lose at most one incidence at its label and that charge was paid in pruning. Map each component of U to its subtree of T and take the union with X. Different images can overlap. Every interior site of the union has degree at least its degree in each individual image using it. Every retained label has an incident edge. Even if pruning has reduced its positive number of incidences to one, it has degree at least three after restoring X. No previously uncharged deficit appears. The union is a nonempty physical subgraph of H of order at most that of the proposed smaller graph, contradicting N. In applications \(X\) is nonempty. This argument uses only proper-subgraph minimality after excluding the small internal components in pruning. It does not require any inference that arbitrary images of a simple cycle through overlapping copies stay simple.

There is a more local obstruction when the old internal degrees are three, except possibly one bivalent. Assume in the replacement the total of omitted labels and interior bivalents is at most one, as when all exterior contacts are cubic with one attachment and there is at most one defect to spend. Then even without H, any trimmed component on a **proper** subset of the labels uses at least one interior bivalent. Its image has a site with an edge toward an omitted branch, and the site's degree is at least two within the subtree and at most three originally. Thus there cannot be two trimmed components, nor can any label be omitted if just one component remains. A tree here with at least two labels cannot lose them all on a budget of one. Consequently the whole old labeled tree survives inside the replacement. No order reduction is possible regardless of the degrees allowed in the replacement.

In particular, in the genuine defect case with nonadjacent cubic neighbors \(s,t\), use as T the four external contacts together with \(s,q,t\). The distances between the contacts are two within a side and four across. The obstruction holds **also for every larger tree** grown around this patch, provided its boundary contacts stay distinct. In the cubic case one can start at the three-leaf star of a deleted cubic site. Neither conclusion depends on a long-order hypothesis. If a proposed smaller patch allows any extra single-passage price, one needs a specific property of the remaining exterior to control it. The cycle-exterior test above indicates why switching a pairing after seeing several passages cannot deal with that extra price on its own.


The local obstruction extends to a **forest** of old trees each with at least three labels and all interior degrees three except at most one bivalent overall. Require no path in F between labels on different old trees, and (1) for the other pairs. Each trimmed component is confined to one old label set. Splitting a label set into two or more parts would require at least two units from the proper-subtree charges or the lost labels. Losing all but one label would also cost at least two. Thus every old tree is represented. In [the simultaneous exterior](simultaneous_exterior.md) one actual exterior enforces all these conditions at once, even with many incidences at a label.

The order test for F in the actual-minimum application holds since the labels are a subset of X and the comparison drops total order. At arbitrary order and without an N test the conclusion is a dichotomy. For the block argument a violation either gives a smaller one-defect subgraph within the patch itself or requires a different single-passage price. For the trivalent old forest, the earlier distance proof is stronger and has no exception.
