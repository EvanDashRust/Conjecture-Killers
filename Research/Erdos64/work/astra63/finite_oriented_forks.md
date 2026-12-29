# Finite fork selection from a compact bank with repeated labels

29 December 2026 UTC. This gives a direct finite alternative to the local-limit arguments in [escaping a compact arm](oriented_escapes.md) and [the powered attachment](oriented_fork_prices.md). In particular the fork is found **before** asking for a reservoir. All constants can be selected by finite recursions from the input bank density, the compact order bound and the requested distance.

## Input and conclusion

Use the [oriented arms](oriented_shores.md) in a finite simple dyadic-free graph X on \(n\le N\) sites, for the one-defect minimum N. Suppose at least \(\beta n\) arms have one common orientation \((a_i,q_i)=(x_i,w_i)\) or \((w_i,x_i)\), with all \(q_i\) distinct. The arms have disjoint \(J_i\)'s of order at most K, and neither outside list meets any \(J_i\). As there, labels on the two sides are disjoint. Let \(H_0\) contain the \(a_i\), all sites of degree below three, and any additional sites to protect.

Fix \(\beta>0,K\) and an integer \(r\ge1\). For some \(\delta,\gamma>0\) and \(n_0\), if \(n\ge n_0,\ |H_0|\le\delta n\), then one can enlarge \(H_0\) to H and choose \(\gamma n\) records of the same type below. Set \(F=X-H\).

* **Two poles.** The compact \(P_i=J_i+x_i\) has two disjoint paths leaving its poles x and y into F, reaching distance r from the support and otherwise avoiding it. The actual passages in P have a power option and a unit change. This case uses the orientation \(a_i=w_i\).
* **One attachment.** A site t has a bounded connected support leading back to H and two paths in F starting at t, otherwise disjoint from each other and the support. Both reach distance at least r from the support. There is a unit adjustment from t to the designated \(a_i\). There is also a power option from t to H, with price at least two. Its label can differ from \(a_i\) only in the orientation \(a_i=w_i\).

The support outside H has order at most \(L+1\), where \(L=K+4+\lceil16/\beta\rceil\) is independent of r. Prices need not coincide. The continuing paths have bounded order depending additionally on r. Entire records, including their continuing paths, are pairwise disjoint outside H, and meet H only at the chosen terminal contacts. Distances are in F. These are two paths to distinct sites on a distant sphere. They are not certified to reach any specified remote set.

## 1. A finite neighborhood selection

Here is a useful degree-cut detail. Suppose the sum of degrees of X is at most \(6n\), as here by deleting one site and using 2-degeneracy below N. For fixed integer S, tolerance \(\epsilon>0\) and a specified positive nonincreasing function g on integers there are finite constants \(\delta,M\) as follows. If \(|H_0|\le\delta n\), there are an integer \(D\le M\) and \(H\supset H_0\) with
\[
          |H|\le g(D)n,\qquad
          |\{v\in F:|B_F(v,S)|>D\}|\le\epsilon n.             \tag{1}
\]
Here \(B_F(v,S)\) includes the center.

Choose increasing thresholds \(d_1,\ldots,d_S\), writing \(P_j=\prod_{l\le j}d_l,\ P_0=1\), and set \(D=\sum_{j=0}^S P_j\). Delete, in addition to \(H_0\), sites of original degree above a final threshold T with \(T\ge 12/g(D)\). At each \(j=1,\ldots,S\) ask that the sum of original degrees in \((d_j,T]\) be at most
\[
                                  \epsilon n/(S P_{j-1}).
\]
The possible choices have a **finite** upper bound without inspecting X. Given a prefix through \(d_{j-1}\), try more than \(6S P_{j-1}/\epsilon\) values of \(d_j\), each starting beyond the entire recursively constructed interval of its predecessor.
 After the last threshold take T as the maximum of \(d_S\) and \(\lceil12/g(D)\rceil\). This recursion terminates. At least one of the disjoint intervals at step j has sufficiently small mass. Choose it and descend into its prefix extension. With M the maximum possible D take \(\delta=g(M)/2\). This gives the first bound in (1).

Explore from a root to distance S. A site at distance \(j-1\) of original degree exceeding \(d_j\), with no earlier threshold violation, can account in reverse for at most its original degree times \(P_{j-1}\) such roots. Use a shortest path back, bounding each earlier branching by the corresponding threshold. Thus all first violations together cost at most \(\epsilon n\) roots. At every other root the elementary branching count gives at most D sites.

Call roots passing (1)'s ball test good. If \(2s\le S\), then at most D good roots lie within distance s of **any one site**: they are all in the radius-\(2s\) ball of any one such root.

## 2. Protecting the bounded tests

Take
\[
                   R=L+r+2,\quad S=4(K+R+4),\quad
       \epsilon=\beta/12,\qquad g(D)=\beta/(1000(D+2)^3).
\]
Use (1) and take \(n_0\) larger than \(1000(M+K+3)^3/\beta\). Drop arms whose J or injective end touches H. This costs at most \(2|H|\) arms. Define the local support B and the designated departure d by
\[
   (B,d)=(J_i,y_i)\quad(a_i=x_i),\qquad
   (B,d)=(P_i,x_i)\quad(a_i=w_i).
\]
All the B are disjoint in F. Their only possible outlets are y in the first case and x,y in the second. They have at least one incident edge to H (two in the first case), and all vertices in their open interiors other than those lost incidences have their full stars. Keep the good roots d.

For every power \(2\le P\le D+2\), take a maximal family of length-P paths between different H labels, internally vertex-disjoint off H, with no internal labels. At most \(2|H|\) such paths exist per power by the [actual projection](two_direction.md#two-local-comparisons). Put all interior sites of the chosen paths into a flag set. Its order is at most \(4|H|(D+2)\). Drop roots within distance \(K+R+2\) in F of any flag. The cost is at most \(4D|H|(D+2)\) by (1). Thus for a remaining root every fold of the encountered H endpoints to one abstract z within its \(K+R+1\) ball, using at most \(D+1\) ordinary vertices, is simple and dyadic-free. A duplicate would open at price two. A dyadic through z would either be old or give a path at some tested power avoiding all flags.

Drop roots in components of F of order at most \(2D+2\). This costs at most \((2D+2)(2|H|+1)\) by the [component count](oriented_escapes.md#counting-overlaps). The preceding bounds leave at least \(3\beta n/4\) indices. All folds to be used have actual order at most \(D+2<N\).

## 3. Reaching a sphere and choosing two arms

The sphere at distance R from B in F is nonempty: the ball lies in the good root's radius-\((K+R+1)\) ball, and its component is larger. There is a path to this sphere leaving B immediately from d. For \(a_i=x_i\), d is the only outlet. For \(a_i=w_i\), if x could not reach the sphere off J, its component in \(F-J_i\) would lie in the radius-R ball of B. Restore J and that component and merge their H contacts. The other exterior incidences at y may be ignored since y already has its two internal edges and \(y_iw_i\). Every site apart from z is full. Prune z if a leaf. The resulting smaller one-defect graph contradicts the good-root fold test.

Contract B to one start within its radius-R ball, retaining the vertex of departure for each outward edge. If there are two disjoint paths from that start to the sphere, except for the common start, one can require at least one departure at d. Indeed start a unit flow on the previous path and augment to two. Split vertices outside B with unit capacity and use unit capacity at the sphere. A simple augmenting path never returns to the source, so the first source arc is still used. Remove any flow cycles and take both paths to their first sphere hits.

Distinct departures at x and y yield the two-pole option. If both depart at d use the original arm to d with the two continuing paths. At \(d=y\), use the raw x-to-y passage in P. At \(d=x\), include the one seam \(w_i y_i\). The [power and unit statements](oriented_spacing.md#available-prices-in-either-orientation) hold with these exact conventions.

Otherwise there is a single vertex t after the contracted start on every path to the sphere, allowing a vertex of the sphere itself. Choose one maximizing by inclusion the component of the start on its deletion. On undoing the contraction call this component U. It contains B and avoids the sphere, and all its exterior neighbors in F consist of t. Indeed any exit from its ball of radius R would have to meet the sphere first. It has at most D sites.

## 4. Counting the trapped supports before extending

Retain \(U\cup\{t\}\), all edges at U within this region, and all U incidences to H, folding their label ends to z. Every site of U is full. There are at most two U incidences to H. Otherwise z would be full, with only t possibly low, and pruning a possible leaf t would leave a forbidden one-defect comparison. The fold is clean by Section 2.

In each component of F the sets U of these single-vertex separators are laminar as sets allowing equality. For the same t they coincide or are disjoint. For different contacts consider two intersecting sets. The component has a site outside both sets and both contacts by the size cutoff. From their intersection go to such a site. If the first separator is met before the second, the first contact still lies inside the second set, and the second contact lies outside the first set.
 This follows since a simple path cannot repeat the first contact when later leaving the first set. Connectedness of the first set forces it to be contained in the second.

For each physical site all the U's containing it lie in a largest one. Each supplies a different B and hence a distinct H incidence in that largest U. There are at most two such incidences. Thus
\[
                                 \sum |U|\le 2n.
\]
Discard the cases with \(|U|>L\), at cost at most \(2n/L\). This is the part of the estimate that does not grow with r.

For every remaining single-vertex separator, t is at distance at most L from B and hence is not on the sphere. There are two disjoint paths from t to the sphere outside U, meeting only at t. Otherwise a further separator vertex exists there by Menger's theorem. It separates the original start from the sphere as well, and its root component contains U and t. This contradicts maximality.

The original d-to-sphere route has a prefix from d to t with open interior in \(U-B\). Thus the unit change on the channel to d extends to t. For a power option merge t and z in the clean folded side. They are nonadjacent since only U contacts to H were retained. If they have a common neighbor, use price two. Otherwise the merger is simple and has degree at least two, with all other vertices full. It forces a dyadic opening from t to z. Unfold its single incidence at z to the actual label. In the orientation \(a_i=x_i\) the two contacts of B to H already use the whole allowance, both at that same x. In the other orientation the power price may require a different label. No route uses an artificial pole-to-pole edge from a comparison.

## 5. Simultaneity

The support outside H at t is contained in \(U\cup\{t\}\), of order at most \(L+1\). The two outer paths avoid it except at t. Every sphere hit has distance at least \(R-L\ge r\) from that support in F. All nonlabel sites involved in a record, including the two paths, lie in the radius-\((K+R+1)\) ball of its good root.
 A greedy disjoint selection loses at most D roots per choice by (1), since intersecting supports have roots within \(2(K+R+1)\) of each other. There were at least \(\beta n/2\) candidates before this last thinning. Keep a larger of the two types among the survivors. This proves the result with, for example, \(\gamma=\beta/(4M)\).

The proof uses the stated finite one-defect comparisons. It has no convergence step. It neither requires the degree sum at H to be small nor claims that choices through a repeated high label can be used more than once on one cycle.

The [finite checks](check_finite_oriented_forks.py) enumerate connected labeled graphs of orders two through five, with one- and two-site contracted starts and all nonempty target subsets off the start. They check the designated departure, the last-separator implication and the nesting order. The [receipt](check_finite_oriented_forks.txt) concerns these finite topology tests, not the general comparison proof.
