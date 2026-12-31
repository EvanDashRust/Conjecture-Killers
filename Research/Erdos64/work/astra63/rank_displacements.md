# Large individual savings or large simultaneous savings with fixed ends

31 December 2026 UTC. The [aggregate channel proof](polynomial_switches.md) detects a single positive change. Here we charge a long displacement to a whole **disjoint bank of changes** unless at least one change is already large. The orders on the two rails need not agree. A longest relevant displacement at each local scale pays also for possible intersections of open paths. We will need the distinction between the number of groups, their individual sizes and the **sum** of available savings.

## 1. Two ordered rails and a metric charge

Use two disjoint nonempty paths X,Y in a simple graph K, with specified directions. Each is a segment of an ambient ring, X read in ring order and Y read oppositely. The only ring sites in K are the two intervals. Assume no ring edge directly joins them. A proper path between rail sites has no internal rail visit and uses no rail edge. Suppose there are p mutually vertex-disjoint proper X,Y paths, each of cost at most Q, where \(Q\ge1\). A direct edge can be such a path. Put \(d_K=d_K(X_{\rm first},X_{\rm last})\).

There is a family of simultaneous individual changes with sum of savings at least
\[
              c\left(p-1-100(Q+1)d_K\right)                    \tag{1}
\]
for an absolute \(c>0\). Each is one shortening on one of the rails or a two-rung switch with strictly inverted order in the indicated orientations. Each has positive saving. All supports, including the old intervals and all new paths, are mutually vertex-disjoint. On **each** rail the portions belonging to different changes occur in the same list order, ignoring absent portions.

A two-rung switch replaces two intervals by rungs joining the early X end to the late Y end and the early Y end to the late X end. It swaps the advancing lanes. Thus one such switch alone retains one circuit of the ambient ring. **Any even number** of these switches, together with arbitrary single-interval changes, leaves two paths with the original pairing between the ends of X and Y. The latter assertion requires the common order and gives independent use also across other rail pairs.

### Extracting the intervals

Give each rail site its rank, the count of the p retained tips on that rail at or before it. Rank is nondecreasing and changes by at most one along a rail edge. For **every** proper path between sites of either or both rails with length t and rank difference d satisfying
\[
                          d\ge100(t+Q),                         \tag{2}
\]
take the closed real interval between its two ranks, keeping a witnessing path. Denote the union of all such intervals by U. Splitting a shortest K-path between the ends of X at successive rail sites, the closed rank intervals of all its pieces cover at least \(p-1\) units of the rank axis. Rail edges and all pieces failing (2) together cover at most \(100(Q+1)d_K\) units. Thus \(|U|\ge p-1-100(Q+1)d_K\), using ordinary length of a union.

For an interval I of length d write \(I^{+a}\) for its expansion by \(ad\) at **both** ends. Say I is good if no interval on our list of length greater than \(4d\) meets \(I^{+6}\). Every original interval lies in \(J^{+4}\) for some good J. Indeed when moving from a nongood interval to one witnessing that fact, each of its points is at distance at most seven times the earlier length from the next interval. Lengths more than quadruple along the chain, so the sum of these distances is at most \(7/3\) times the last length.

From the good intervals in decreasing order of length take a maximal greedy selection with their \(I^{+20}\)'s pairwise disjoint. The union U is covered by the \(I^{+50}\)'s of the chosen ones. A missed good interval J had its expansion by twenty meet the corresponding expansion of a chosen interval at least as long. Even its expansion by four is then inside the chosen expansion by fifty. Hence
\[
                          \sum_{\rm chosen} d\ge |U|/101 .
\]

### Recovering actual switches

For a chosen \(I=[a,b]\) with \(d=b-a\), a witnessing same-rail path replaces an interval of length at least d with cost at most \(d/100\). Otherwise take the witness between X rank b and Y rank a, interchanging the rail names if needed. At least d retained paths go from X rank at most b to Y rank greater than a. At most \(2\lceil d/4\rceil\) of them have X rank above \(b-d/4\) or Y rank below \(a+d/4\). Choose any of the others. Its rank interval meets I. Its length in **rank** is at most \(4d\), since a larger one would satisfy (2) by the Q cutoff and violate goodness of I. Thus both its tips have ranks in \(I^{+4}\).

These two paths have strict inverted order, with separations on each rail at least \(d/4\). If disjoint, take them as a switch. If they intersect internally, join the two X tips through an intersection and simplify to a single proper return. Either operation costs at most \(t+Q\le d/100\) for new edges. It saves at least \(d/5\). The old intervals used have ranks entirely in \(I^{+4}\).

Distinct operations cannot intersect. Their rail sites have ranks in disjoint expanded intervals. If two of their open paths meet, joining one tip of each to that meeting and removing loops gives a proper path of cost at most \((d_1+d_2)/100\). Its ends are separated by more than \(16(d_1+d_2)\) in rank because of the disjoint expansions by twenty. This path satisfies (2), and its interval contradicts goodness at both selected intervals. This also proves the common order. Equation (1) follows with \(c=1/505\). In particular rank proximity alone was never used to infer actual disjointness.

## 2. Large-edit alternative at one step

Take the setup of [polynomial switches §§2–4](polynomial_switches.md#2-a-single-edit-at-two-distinct-scales). In particular G is simple dyadic-free on \(n\le2N\) sites with N the one-defect minimum. Use a small fixed \(0<\beta\le1/40\), with the original low count z and the original distances D on each tested real portion bounded by \(O(n^{1-10\beta})\). Allow \(t=O(n^{1-\beta/2})\) damage sites covering erased edges and removed vertices. The current ring can use formal links, whose ends are among \(O(n^\beta)\) protected vertices. Suppose its **real** length \(m'\) is at least \(n^{1-\beta/100}/2\). Use
\[
  g=\lceil n^{1-\beta}\rceil,\qquad r=\lceil n^{1-3\beta}\rceil,
       \qquad Q=\lceil n^{\beta/12}\rceil,\qquad
           p_* = n^{1-\beta/24}.
\]
For all sufficiently large n one of the following occurs.

* There is an edit dropping fewer than g old edges with a saving of at least r in **each** individual change. It uses one single-interval replacement, one binary switch, or two binary switches together as in [protected switches §2](protected_switches.md#2-a-rescaled-one-step-test). The edit keeps one ring.
* There are independent groups each saving between 1 and \(2r\), with **sum of savings \(\Omega(p_*)\)**. Each group is a single-interval replacement or a pair of binary switches in a common pair of channels. Every subcollection of the groups preserves the boundary pairing on each channel. Their supports, each touching at most four intervals of the old ring, are mutually vertex-disjoint.

Both alternatives avoid the protected sites and use only physical edges for their changes.

Suppose the first alternative fails. Reuse [the channel partition](many_prescriptions.md#4-intervals-with-just-one-opposite-partner) and [the disjoint balls](polynomial_switches.md#3-two-aggregate-tests), with the changes below. Only the geometry and aggregate metric estimate of that proof are needed.

* There are \(k=O(n^\beta)\) bins with at most \(\lfloor g/100\rfloor\) sites apiece, missing all protected sites. A same-bin proper return has displacement less than its length plus r. Two proper rungs between the same two bins with inverted tip orders have summed displacement less than their total length plus \(2r\). Otherwise one switch or one of the two like-bin walks at an intersection suffices.
* Use links of cost at most r and witness source gaps greater than \(20r\). Within such a witness to two distinct sites the order rule still forces reverse arrivals in ring order. Different links from such separated sites of one bin have private interiors by the same-bin test. The four-jump obstruction still works, since **both** switches save more than \(18r\). This gives \(O(k^2)\) pairs of intervals as before, with \(O(k^2 r)\) exceptional ring sites H.
* Use margins of \(3r\) and off-ring balls through \(\lfloor r/2\rfloor\). Their disjointness and cut coverage follow by the same two-source test. An ear between sources in different pairs in the same bin would cost at most r over a span greater than \(6r\), and a short same-bin exit from a permitted source beyond its interval is impossible. The chosen induced regions \(K_i\) thus have a common cut cover of size \(O(k^2r+n/r)=O(n^{1-\beta})\).

In doing this we can additionally require that **every new path have length at most the number of old edges dropped**. This is automatic for each profitable edit. No threshold on the lengths of the paths used for distance measurements is needed.

Let \(P=\sum_i p_i\) be the summed maximum number of vertex-disjoint paths between partners in their own regions, counting tips. For empty partners set \(p_i=0\).

### Many crossing paths

If \(P\ge p_*\), use one maximum packing per region. Trim to proper rungs and retain only those of length at most Q. Disjointness of the regions gives total loss \(O(n/Q)=o(p_*)\). Over the pairs with \(p_i>0\), use the distance across X in the connected \(K_i\). By [Vivian 676 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/607e1d73/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-676.md) the sum of these distances is
\[
        O\big(k^2D+z+((k^2D+t+k^2r+n/r)n^2)^{1/3}\big)
                                  = O(n^{1-\beta/6}).
\]
Apply §1 with Q and the actual retained counts. Since \(Q n^{1-\beta/6}+k^2=o(p_*)\), the total saving is \(\Omega(P)\). Every individual change saves less than r. Otherwise, since X,Y are short bin intervals and each two-rung switch by itself would keep one ring, it would give the first alternative.

Keep all single-interval changes. On each pair group consecutive two-rung switches into twos in the common order, dropping any unmatched last one. The total lost saving is \(O(k^2r)=o(p_*)\). By the lane swap in §1 any choice of groups restores the original end pairing on **every** interval pair. It therefore really does preserve one ring despite arbitrary order of the different channels round the ring.

### Few crossing paths

If \(P<p_*\), name the longer interval of each pair X. Their summed length is \(\Omega(m')\), since the number of protected sites and intervals is negligible. Restore only the X sides using a vertex separator of size \(p_i\) per pair as in [the earlier aggregate test](polynomial_switches.md#3-two-aggregate-tests). Precisely, keep components meeting X after the separator deletion, restore all X sites and induce. The new regions are connected, disjoint and meet the ring just in their own X. Add all separator sites to the cut cover. The sum of the distances across the intervals within these regions is
\[
                   O(n^{1-\beta/6}+(P n^2)^{1/3})
                      =O(n^{1-\beta/72})=o(m').
\]

Take one shortest path in each. Split at visits to X. The union of their closed index intervals covers the full axes. Pieces of displacement less than twice their length cover \(o(m')\) in total. The other pieces are proper returns. Greedily retain closed spans in decreasing length order, rejecting any meeting one already kept on its axis. Each rejection lies in the expansion of a kept interval by its own length on either side, where the expansion uses the kept length. Thus at least a third of the covered length is retained. The returns have private interiors by simplicity of each shortest path and the separate regions. Each saves at least half its span and less than r by failure of the first alternative. These single replacements are independent, with total saving \(\Omega(m')\). This proves §2.

## 3. A polynomial bank with large total movement

Use [the physical hypotheses and \(\beta\) of polynomial switches](polynomial_switches.md#4-fixed-budget-iteration), so \(\beta=\min(\epsilon,\lambda,1/4)/10\), with \(m\ge n^{1-\beta/100}\) and \(O(n^\beta)\) prescribed sites or edges on C. Every sufficiently large instance admits a base cycle that differs from C in \(O(n^{1-\beta/2})\) edges, and **independent positive savings of a common scale** on this base, through the same marks. Specifically, for some integer \(a\ge1\) there are k groups with savings in \([a,2a)\), with
\[
                 k\ge n^{\beta/7},\qquad
                 k a\ge n^{1-3\beta}.                           \tag{3}
\]
One may require all selections together, including the base change, to use only \(O(n^{1-\beta/2})\) changed edges. There are at most four intervals per group. This implies a substantial span at one scale, not necessarily an arithmetic progression of that span.

To prove this, iterate §2 with the same thresholds at most \(l=\lfloor n^{\beta/2}\rfloor\) times, using the same [formal links](protected_switches.md#3-iterating-with-the-correct-wiring) for any large steps. The damage budget is \(O(n^{1-\beta/2})\), and the remaining real length stays at least \(m/2\). Every tested distance in G has both ends on the original C, since only real subintervals left after the earlier deletions are tested.

If all l steps are large, apply [the independent group extraction](switch_cubes.md) to the resulting switches as in the fixed-budget proof. We obtain \(\Omega(n^{\beta/6})\) groups, each saving at least r. They and any one held switch belong to a union of size \(O(lg)\). A dyadic class with the most groups gives (3), since a is then greater than \(r/2\). One may also apply [Vivian 677](https://github.com/EvanDashRust/Conjecture-Killers/blob/607e1d73/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-677.md) for the larger independence exponent.

Otherwise take the second alternative the first time it occurs. Restore the earlier steps in their changed states to form the new base cycle. The new groups have no common site with those earlier supports. A dyadic class with M groups and lower endpoint a has
\[
           M a\gg n^{1-\beta/24}/\log n,\qquad a\le 2r .
\]
Keep just
\[
             k=\lceil n^{\beta/7}\rceil+\lceil n^{1-3\beta}/a\rceil
\]
of smallest support order. For large n we have \(k/M=O(n^{-2\beta})\) by the two displayed bounds. Disjointness makes their summed order \(O(n^{1-2\beta})\). The used old and new routes cover at most twice this number of edges, regardless of any other edges present. All subsets still work. This proves (3).

Two independent reviews checked the intersection argument, the simultaneous pairing and the scale bounds. The [checks](check_rank_displacements.txt) concern rank intervals, intersecting paths, literal circuits and exponents. The argument requires no assumption that distinct routes in a graph are disjoint merely from disjoint ordered projections. Any direct use of (3) in a reservation argument would also need the requisite **outside pairing**.
