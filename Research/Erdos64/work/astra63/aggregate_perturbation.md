# Perturbing an interval family from sparse access rank

29 December 2026 UTC. This supplies an aggregation step between a sparse rank statement and [the traversal conversion](corridor_conversion.md), using [external distance](external_distance.md). All estimates are in physical edge units. A local terminal problem may extend far beyond the interval for which it was retained. The construction controls its two **extreme original contacts**.

## Input

Let P be a path from the prescribed first to last terminal, with maximum terminal price p tending to infinity. Work in a finite simple dyadic-free G of order at most N. Let A,B be the two disjoint short rails with the order and the two elementary tests of [conversion](corridor_conversion.md#setup-and-conclusion). In particular A has the following property. Any simple path between A sites meeting P only in A is at least as long as their A separation, by splitting at successive A visits. There is no monotonicity requirement on those visits.

Use the retained A bands from the adjusted short traversal. We state the needed data independently. The closed bands \(I_j\) are in A order with disjoint interiors, lengths \(L_j\) tending uniformly to infinity and total \(O(p)\). There are \(o(p)\) bands, and the number of A edges outside their union is \(o(p)\). At the two ends of each band there are actual bracketing rungs. Their prices and errors in A position are bounded by \(s_j\), and their B tips are each within \(s_j\) of one specified B site \(v_j\). We require
\[
        \sum_j s_j=o(p),\qquad
        \sum_{j} d_G(v_j,v_{j+1})=o(p).                          \tag{1}
\]
The second sum uses successive retained A bands, not successive sites on B. It holds for the adjusted traversal. Use the adjusted right opposite site of each band. Those positions occur along the bookkeeping traversal in order. One can follow the actual rungs of that traversal in the same order with total additional motion at most a fixed multiple of the sum of their prices, allowing visits to the exact adjusted positions along little side walks. This is a walk for distances, so meetings do not matter. Omitting marked or short bands leaves the distance sum bounded by the same total. At a fictitious rail end include the distance between the paired end sites in the corresponding error. It is \(o(p)\) by [metric collapse](gap_collapse.md). The adjusted end itself still supplies its rail-boundary order inequality. Alternatively the first or last band can be omitted if individually \(o(p)\).

In applying the rank estimates one may require actual guides on both sides. On trims with a unique partner at each end and full limiting contact coverage, an initial or final band at a fictitious endpoint is itself \(o(p)\). Otherwise a true adjacent reference limiting to the opposite boundary would meet the interior of the first rail or its wrong boundary, forbidden by uniqueness. If the traversal has no true switches it pays for one entire rail, impossible when both rail lengths are linear.

At every A site x write
\[
            q(x)=\min_{w,R}\big(|x-w|+|R|\big),
\]
over A sites w and proper rungs R from w to B, using infinity if absent. A path from x to B with all earlier P visits in A must cost at least \(q(x)\), by the same-rail property. For fixed \(\eta>0\), put
\[
       T_\eta=\{x\text{ strictly inside some }I_j:
                                     q(x)\ge\eta L_j\}.
\]
A definition using only permitted proper rungs also works if all occurrences of q here use that same restriction.

Use a graph F containing A with no other P sites, and with all G stars at its sites except for \(o(p)\) ordinary low or marked sites and possible missing edges to B. More precisely all sites outside these marks have degree at least three when their B incidences are restored. The **rank input** is that for every fixed \(\eta>0\) there is a set \(Z_\eta\subseteq V(F)\) of size \(o(p)\) such that in \(F-Z_\eta\) no surviving \(T_\eta\) site reaches a site with such an incidence to B. By Menger this follows from sublinear rank of the corresponding disjoint paths in F, including singletons. Appending an edge to B permits repeated B ends.

Under the hypotheses of [distant strip rank](distant_strip_rank.md) this input follows with \(S\to\infty\) much smaller than the least retained \(L_j\). Indeed \(q(x)\) is at most the F-distance to B whenever the specified rungs are allowed, and the guide cost \(W(x)\) there is at most \(L_j+2s_j\) on \(I_j\). Use the rank theorem with tolerance \(\eta/4\) after dropping bands with \(s_j>L_j/2\), of total length \(o(p)\). There is a true reference by the previous end convention, or one can simply drop the two fictitious-end bands when their lengths are \(o(p)\).

The conclusion is the required perturbation. Fix a closed fractional subband \([a,b]\subset(0,1)\), \(a<b\), on each \(I_j\). Outside bands of total length \(o(p)\) there is a rung with A tip in this subband and price \(o(L_j)\), uniformly.

## 1. Keeping the whole sparse-access part

Suppose for some fixed \(\epsilon>0\) there is a family of bad bands of total length \(\Omega(p)\), with no permitted rung of price below \(\epsilon L_j\) from the specified fractional subband. Retain as a witness the middle half of that subband in each bad band, rounded inward. Each witness has length at least \(cL_j\) with fixed \(c>0\). Throughout it \(q(x)\ge c' L_j\) with \(c'>0\) fixed, since the distance along A to the exterior of the subband and the price of an interior rung both have this lower bound.

Choose \(\eta\downarrow0\) sufficiently slowly that the rank bound still holds and \(\eta<c'\). Use the cut Z for \(T=T_\eta\) on **all** the bands. In \(F-Z\) retain all components meeting \(T-Z\). Restore Z and all F edges between retained vertices. Every retained site off Z still has all its F edges. No such site has a missing B incidence by the cut property. Thus there are just \(o(p)\) deficient sites altogether in the retained union. This also covers all original marks. Every site of T was retained, so each witness is present as a whole A interval inside one component.

## 2. Component hulls and aggregate budgets

Use only components H carrying at least one witness. Write \([u_H,v_H]\) for the interval between their extreme A sites. The union of these hulls has length \(\Omega(p)\). Use an inclusion-minimal subcover of the union by the hulls. Their left and right ends increase strictly together and no three have a common point, since the first and last of three meeting intervals would cover the middle one. Taking alternate intervals gives a family of disjoint closed hulls of total length \(\Omega(p)\).

For the components in this family write \(d_H,m_H,z_H\) for the minimum and maximum simple terminal lengths between their indicated extreme sites and the number of deficient sites in H. We have
\[
         \sum d_H=\Omega(p),\qquad
         \sum m_H\le p,\qquad \sum(1+z_H)=o(p).                  \tag{2}
\]
The first assertion is by the A distances, irrespective of missed portions of the hull. For the second, take the maxima on the separate components. All their P contacts are within the respective hulls, so the simultaneous substitutions give one simple terminal path. The last assertion follows from the count of the witness bands and the total losses in the retained union.

One structural fact controls endpoint costs. **Each original band meets at most three of the selected hulls in a positive-length interval.** At most two can meet one of its ends. Each further hull would be contained in the band, hence must contain its very own witness, since each selected component carries a witness and all other witnesses lie strictly inside other bands. This is possible for at most one hull.

## 3. Reaching the short traversal

We show
\[
                       \sum_H d_G(u_H,v_H)=o(p).                \tag{3}
\]
For the left end u of any selected hull take the first original band meeting the hull in a positive-length interval. If u is to the left of this band, follow A to the band end. The total cost over these portions and the symmetric portions at right ends is \(o(p)\), since they are disjoint on A and use only the uncovered edges. A hull has positive-length intersection with at least one band by its witness.

Let x now be the endpoint or the advanced endpoint in its band \(I_j\). It can reach \(v_j\) in G at cost \(O(\eta L_j+s_j+1)\). Near a band end within \(2(\eta L_j+s_j+2)\) this uses the corresponding reference and the small B displacement. Otherwise x is still the original left end of the hull. Its A predecessor is not in T, since if retained it would be in the same component, contradicting extremality of x. This predecessor lies strictly inside the same band. Its q-cost is below \(\eta L_j\).

Go one edge left and follow A to a start w giving this bound, then its short rung. Its B tip is between the B tips of the two references. Indeed w is separated from the two actual A tips by more than \(\eta L_j+s_j\), so a strict inversion is impossible by the elementary tests. Thus this B tip also reaches \(v_j\) within the stated budget. With a fictitious boundary replace the corresponding order check by the rail boundary itself. Reflect the argument at the right end of the hull.

Sum these costs over the chosen hulls. By Section 2 each band is used at most six times for the endpoint estimate, so (1) gives \(O(\eta p)+o(p)=o(p)\). Between the recorded first and last bands of each hull pay the successive distances in (1). No gap between band indices is charged more than once, since the hulls are disjoint. This proves (3).

Now the [external distance bound](external_distance.md) on this family contradicts (2). The short ambient paths in (3) may meet the corresponding components, and need not be mutually disjoint. Their only use is in this distance comparison. The conclusion for fixed price tolerance follows, and diagonalizing that tolerance gives the uniform \(o(L_j)\) offers asserted at the start.

This is a written implication of the rank and distance inputs, not an independent rank proof. The endpoint count uses the whole high-q set in the original cut, even though only one witness per bad band was charged. A cut tested only at the witness sites need not have the endpoint property of Section 3.

[Finite controls](check_aggregate_perturbation.py) with [receipt](check_aggregate_perturbation.txt) test taking whole connected components, restoring the cut, choosing the component hulls and paying their endpoints by the bands and intervening gaps. They do not certify the external distance or rank inputs.
