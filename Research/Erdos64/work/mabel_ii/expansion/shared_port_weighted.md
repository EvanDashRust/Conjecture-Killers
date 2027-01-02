# Charging the deleted edges by the actual price of the old circuit

2 January 2027 UTC. We refine [asymmetric shortening](port_asymmetric.md) for arbitrary nonnegative edge charges. Only a downward movement of the physical baseline needs control. In particular [the incidence transition](shared_cell_transition.md) needs **no aggregate bound** on the minima when an individual upper bound is given.

## 1. Weighted edit

Work in a simple connected graph F of order at most n with the [ambient bisection property](metric_price_power.md#1-statement) at \(T=n^{o(1)}\). Let C be a simple cycle of length m and e one specified edge. Give the C edges nonnegative charges summing to W, and assume for a fixed \(\epsilon>0\)
\[
                       m\ge n^\epsilon,\qquad
              \max_{a\in E(C)} w_a \le W n^{-\epsilon}.
\]
The zero total W is allowed. For each fixed \(0<10\delta<\epsilon\) there is a strictly shorter simple cycle \(C'\) through e such that
\[
  \boxed{\begin{split}
      |E(C)-E(C')|&\le m n^{-\delta},\\
      \sum_{a\in E(C)-E(C')} w_a&\le W n^{-\delta},\\
      |E(C')-E(C)|&\le n^{4\delta+o(1)} .
  \end{split}}                                                  \tag{1}
\]
We do not prescribe charges on the new edges.

Use the prescribed-edge construction of [the original metric proof](metric_price_power.md). On \(P=C-e\), give each edge an auxiliary length
\[
                      1+m w_a/W ,
\]
using one when \(W=0\). The sum is at most \(2m\), and the maximum is at most \(B=2m n^{-\epsilon}\) since \(m\ge n^\epsilon\). Keep every actual edge length one for **shortening**, bisection, and new-edge counts. Only the budget for deleting old edges uses the auxiliary lengths. Set
\[
   g=m n^{-\delta},\qquad k=10+\lceil1000m/g\rceil,\quad
   r=\lceil100(T+1)\rceil,\quad b=10^4r,\quad R=10^9kr,
   \quad q=10^5r,\quad U=m/k^4 .
\]
Assume that no strictly shorter path in the test drops old edges of total auxiliary length less than g while adding at most \(C_0 r q k^4\) new edges, for a sufficiently large absolute \(C_0\). The needed bounds are
\[
   BR=o(U),\qquad q k^2 U=o(g),\qquad
             B q (k^2+m/U)(R+b)=o(g).
                                                                    \tag{2}
\]
Indeed the ratios are at most \(n^{5\delta-\epsilon+o(1)}\), \(n^{-\delta+o(1)}\), \(n^{6\delta-\epsilon+o(1)}\), respectively. No geometric unit in the proof is changed into a weighted physical edge.

## 2. Checks on the transfer of the shortening proof

* Every strictly shorter link through r has **auxiliary span** at least g, and so ordinary span at least \(g/B\gg r\). Here and below a link is otherwise off P, excluding the prescribed edge. The [coverage proof](metric_price_power.md#2-the-initial-domain) at ordinary scale r is unchanged. Indeed absence of short links near a position forces the same short geodesic test. Choose a shortest span without a robust crossing if needed, minimizing its auxiliary length. The enlargement by \(20r\) is in ordinary positions. A strict subspan has smaller auxiliary length. The resulting domain has auxiliary length at least g, hence ordinary length much larger than r. It has the same coverage inside the two margins.
* Divide the domain by auxiliary coordinates into consecutive bins of auxiliary diameter at most \(g/50\). There are at most k bins by a regular grid, and a within-bin interval has ordinary length at most its auxiliary diameter. The [two-link inequalities and center construction](metric_price_power.md#3-centers-and-ordered-lists) apply. All pairs of nearby tips whose shortening test is needed are in one bin or otherwise have auxiliary span below g.
 A four-link reversal drops at most four within-bin intervals. It pays more old **ordinary** edges than it adds by ordinary source separation. The recorded coordinates, inversions, centers and anchor steps use ordinary positions as before, with \(O(k^2)\) rectangles and centers.
* Change only the test of a **small** step. In each projection its advance, measured between the two recorded anchor sites, must have auxiliary length at most U. All other steps together number at most \(2m/U\) by disjoint projection interiors and positivity. The [q-step projection proof](metric_price_power.md#4-projection-forces-a-stellar-exit-in-a-run) still uses ordinary geodesics and rank displacement. A same-rail or reversed-pair comparison drops just one or two within-bin intervals. An initial exit to another bin would be a short link by its ordinary distance to the bin end, just as in that proof.
* The [peeling rule](metric_price_power.md#5-exposed-parts-and-the-number-of-offers) gives \(O(k^2)\) central pairs and \(O(q(k^2+m/U))\) peeled steps and tails. All hubs have summed auxiliary length \(O(B q(k^2+m/U)(R+b))=o(g)\) by their ordinary lengths. Each central end uses an old portion of auxiliary length at most \((q+10)U+O(Br)\) by the new small-step test and the recorded errors. All the candidate spacing and the relative order of their two tips are still in ordinary coordinates.
* In [the candidate conflict bound](metric_price_power.md#6-conflicts-and-real-landings) two Y starts met by a common candidate are separated by more than \(10r\) ordinary edges. They can be connected at cost through \(3r\) otherwise off P, so they must be at **auxiliary** distance at least g. Hence there are at most \(1+2m/g\le k\) such starts. The same independent selection, conversions and forest rule apply at the original new-edge costs. No target can be in its own hub because the auxiliary loss would be \(o(g)\) and the ordinary distance exceeds the cost of its new approach.
* In [the final physical assembly](metric_price_power.md#7-one-path-and-the-old-edges-actually-lost) every paid old portion is measured at its **ordinary** length when verifying strict saving. The total auxiliary loss is bounded by (2) times an absolute constant, counting the end portions and all hubs. As in [the asymmetric count](port_asymmetric.md#2-rebalancing-the-trimming-lengths), all intermediate tests use only \(O(r)\) new edges and the assembled shortening adds at most \(O(rq(k^2+m/U))\). Every altered orientation along P still uses the same undirected edges. This contradicts the chosen denial.

Restoring e yields (1) since one unit of old auxiliary length pays for one old deleted edge and \(W/m\) times that length pays for its charge when \(W>0\).

## 3. A circuit with large baseline has a long interval above it

Use the bipartite F and the [two finite menu requirements](shared_cell_transition.md#1-setup-and-finite-price-data) there, including the subpower connector bounds and original metric assumption. Write \(d_i\) for the least price on the turn of a region \(U_i\), and \(B(C)\) for the minimum physical length over **all** compatible choices on C. Put
\[
           M=\max(1,\max_{i,C}d_i)
\]
over all turns of all simple circuits in F. No condition is imposed on the sum of these minima over a circuit. We claim
\[
                            \boxed{\quad B(C)\le M n^{o(1)}
                                             \quad\text{for every C}.} \tag{3}
\]
In particular the total of the actual minima on any circuit has this bound, and so does its number of edges.

Fix \(0<\epsilon<1/4\). Suppose \(B=B(C)\ge M n^{2\epsilon}\), and let l be the circuit length. We have \(B\ge l\). In a minimizing assignment, charge each open-region passage its own price plus the following connector's price in one orientation of C. The combined charges sum to B. Each is at most \(M+3D_0\), since the connector costs are through \(D_0=n^{o(1)}\) and changing one passage and two adjacent connectors is always permitted. Thus \(l\ge n^\epsilon\) eventually.

Choose one of three independent classes of the cyclic order of the open passages carrying total charge at least \(B/3\). Each class consists of nonconsecutive passages. As in [the moving-label argument](shared_cell_transition.md#3-an-interval-near-the-actual-minimum), vary that class, absorbing the two neighboring connectors into each varying menu. The adjusted minima sum to at least \(B/3\) and at most B. Each adjusted menu has a unit pair and count minus one at least c times its maximum, with \(1/c=n^{o(1)}\).

Use the same price bands and independent interval construction at \(\theta=n^{-\epsilon/4}\). The \(n^{\epsilon/4+o(1)}\) or fewer set-aside terms have total adjusted minima \(o(B)\), since each is at most \(M+4D_0\). The retained sum P of adjusted maxima is at least \(B/4\). The resulting single interval of actual cycle prices satisfies
\[
     B\le\min I\le B+\theta P+n^{o(1)},\qquad
     \max I\ge(1-\theta)P-n^{o(1)},\qquad
               \max I-\min I\ge c P/2
\]
eventually. Indeed the untrimmed widths sum to at least \(cP\), and the endpoint losses are at most \(2\theta P+n^{o(1)}\) together. Thus \(P=O(B)\) by dyadic exclusion. In particular
\[
     \min I-B\le B n^{-\epsilon/4+o(1)},\qquad
                           \max I\ge B+B n^{-o(1)} .            \tag{4}
\]

## 4. Only a downward jump must be small

Give each edge of C incident with region i charge \(d_i+D_0\). The summed charge W is at most \(O(B+lD_0)=B n^{o(1)}\) and at least a constant times B. The maximum is at most \(M+D_0\le Wn^{-\epsilon}\) eventually. Use the metric projection of the whole partition and apply (1) with \(\delta=\epsilon/20\).

To bound the possible decrease in B, keep the minimizing choices of \(C'\) on every unchanged turn when going back to C. On C at every different turn use its own minimum. Such a turn has at least one old edge deleted in the shortening. At most a constant times the number of those deleted edges many original connectors need fresh pricing, as a change to a passage affects only its two connections, and a changed connector on the circuit also meets a changed edge. Thus for a fixed constant c' we have
\[
       B(C)-B(C')\le c'\sum_{a\in E(C)-E(C')}w_a
                                      \le B n^{-\delta+o(1)}.   \tag{5}
\]
There is **no bound needed here for how much the baseline can increase**.

Continue at every circuit whose baseline is at least \(M n^{2\epsilon}\) until reaching the first one below this threshold. This happens because logical circuit length decreases strictly, and (1) is always applicable above the threshold. If the starting price exceeded \(M n^{3\epsilon}\), choose a dyadic \(P_0\in[2M n^{2\epsilon},4M n^{2\epsilon})\). At the first crossing to baseline strictly below \(P_0\), say the new baseline is \(B_1\), (5) ensures \(B_1\ge P_0(1-n^{-\delta+o(1)})\). To ensure that the lower interval edge is reached too, instead take the first crossing to below
\[
                               P_0(1-n^{-2\delta}).
\]
That new baseline is still at least \(P_0(1-n^{-\delta+o(1)})\), hence above the continuation threshold. Equation (4) puts \(P_0\) in its actual interval, impossible. This proves (3).

For every C the sum of its unadjusted maxima \(p_i\), apart from \(n^{o(1)}\) exceptional turns, is at most \(M n^{o(1)}\) too. Apply the price grouping separately on each of the three nonconsecutive classes, at a fixed sufficiently small positive trimming parameter. The [singleton convention when a trimmed interval is empty](shared_cell_count.md#7-an-overlap-charge-without-any-metric-hypothesis) still yields the bound by dyadic exclusion with fixed choices at all other turns. Each adjusted maximum is at least the unadjusted one. In particular every circuit has only subpower many turns with maximum at least \(M n^{-o(1)}\), without any lower bound on those turns' individual price ratios. This does not control the absolute size of the greatest minimum M.

[Finite controls](shared_port_weighted_check.py) and [receipt](shared_port_weighted_check.txt) check the two length units, the one-sided comparison and crossings of the dyadic threshold.
