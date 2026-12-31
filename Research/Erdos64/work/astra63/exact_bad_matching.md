# A sparse matching of nonzero quadrupled prices in the exact phase

31 December 2026 UTC. This concerns only the **exact** case of [simultaneous changes](simultaneous_changes.md#2-physical-setup). It also uses the rank idea of [the displacement test](rank_displacements.md) and [Vivian 676 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/b47d83cb/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-676.md#1-a-summed-intrinsic-metric-estimate-on-disjoint-components). The use of \(4p\) rather than \(2p\) avoids losses of order \(m/e\) at a fixed modulus e.

## 1. Statement

Use the physical setup, the final cycle C, protected regions and V of the simultaneous-changes result. Reduce the fixed parameter to \(0<\beta\le\min(\epsilon,\lambda,1/4)/20\) in that construction. Its estimates still hold, since \(\epsilon,\lambda\) were needed as lower bounds relative to \(\beta\). Thus z is \(O(n^{1-20\beta})\), and original G-distances between points of C are \(O(n^{1-20\beta})\). The latter uses that the old and new cycles share edges. The damaged graph F contains C. The removed or covered old incidences together with all sites of protected regions can be charged to \(O(n^{1-\beta/50})\) labels. The number of protected arcs on C is \(O(n^{\beta/8})\).

Assume an integer e divides the difference between each two actual states using the same outside-compatible pairing in any admissible test. At most six unprotected closed intervals, each with at least one edge, are needed in a region. Every test is on the current C and uses no protected site. Take
\[
                B=\lfloor n^{1-4\beta}/100\rfloor,\qquad
                Q=\lceil n^{\beta/4}\rceil .
\]
Cut the unprotected runs of C into \(k=O(n^{4\beta})\) disjoint bins of at most B sites, by consecutive subdivision. A proper path has two different C tips and otherwise stays off C, avoiding all protected sites and using no ring edge. Call such a path bad if its length p satisfies \(e\nmid 4p\). For **any** family of vertex-disjoint bad proper paths whose two tips belong to different bins,
\[
                         \#\text{paths}\ll n^{1-\beta/150}.     \tag{1}
\]
Neither a degree bound nor a restriction on any unchosen family of paths is needed.

The same assertion holds with smaller bins, in particular \(B'=\lfloor n^{1-4\beta}/(100T^2)\rfloor\) for \(T=\lceil n^\theta\rceil,\ 0<\theta\le\beta/10^6\). Use \(k=O(n^{4\beta+2\theta})\) instead of \(O(n^{4\beta})\) for the number of bins. Keep B as an upper bound on the volume per bin or short path. All estimates below allow this increase in k. In particular \(k^3n^{1-20\beta}=O(n^{1-8\beta+6\theta})\) still costs \(O(n^{1-\beta/50})\), as does \(k^3Q^3\).

Discard every member of length above Q, costing \(O(n/Q)\). Use just the remaining matching. Every local comparison below uses at most six bins and at most six paths of lengths at most B, so has order below \(20B\le\min(V,n^{1-\beta/20})\), and price difference within V. A bin with a used two-point interval is never a singleton.

## 2. A freed interval cannot face five bad paths

An activation is one physical change yielding a single tour. Suppose it leaves an old open interval unused and another closed interval intact. Allow the intact interval to be a tail on the same bin as another cut, or traversed backwards. Five unused bad matching paths cannot run between these two intervals, missing the activation resources. Here the empty and intact intervals are disjoint. The tips on the unused side must be strictly inside its old gap.

Indeed choose a monotone triple among the five by the elementary subsequence bound (the two monotone ranks distinguish the entries in the absence of a triple). Read the two intervals in orders making the three positions increase on both. Write \(x_i\) for positions on the intact segment, \(y_i\) on the unused one, and \(p_i\) for the prices. For **each pair separately** substitute across its old gap on the intact segment via the two paths and the intervening part of the unused segment. It is a real single-arc replacement on the activated tour. Its saving is
\[
                    G_{ij}=x_j-x_i-(y_j-y_i)-p_i-p_j .
\]
For this test the region of the original C includes all intervals changed by the activation, the intact test interval, and all the actual new paths under consideration. We can use the whole bins involved, retaining the unused parts of the original arcs whenever the state uses them. Both states have a single tour, keep exactly the same **activated** pairing between the outside ports, and have no further component. The replacement does not change that pairing since the intact segment lies on a single paired path within the region, and its detour avoids everything else used. Hence \(e\mid G_{ij}\). No divisibility of either single path price has been inferred from a pair. But
\[
                     G_{12}+G_{23}-G_{13}=-2p_2 ,
\]
impossible. We call this the five-path test.

Here and below an activation by two paths joining two different bins has the following meaning. Drop the two gaps between the tips, keeping their endpoints, and insert the paths. If the four tips alternate by paths around C, this gives one tour. Otherwise it gives two circuits. If available, use two further paths with an interval on each resulting circuit to join the circuits, by removing those two intervals and inserting the two further paths. They work in either order. This uses disjoint physical supports, with no two simultaneous demands at a boundary tip.

## 3. A monotone list at every pair

Fix a bin pair I,J and the matched paths between them. Order each bin in the **same** cyclic sense around C for this section. Call two paths increasing if their order agrees. They then activate alone as above. All increasing pairs have a single common residue c for their summed savings, measuring one pair at a time. Indeed, in the two whole bins the new pairing joins the two initial ends to one another and the two final ends to one another. The exact test therefore compares **any two** such activations in this fixed pairing.

For three increasing rows, with coordinates \(x_i,y_i\) on the two bins, the savings are
\[
               D_{ij}=x_j-x_i+y_j-y_i-p_i-p_j\equiv c\bmod e .
\]
It follows that \(c\equiv -2p_2\bmod e\), so \(2c\not\equiv0\bmod e\). If we have such a triple, there cannot be two increasing pairs with their closed ranges disjoint on both axes and the order of the two ranges reversed. In fact these two switches together give the **original** pairing in the two whole bins. Reading I forward and J backward, each exchanges the two continuing paths, and they occur in the same order in those directions. Applying both restores the original connections with total saving \(2c\bmod e\), impossible.

For each increasing pair there are at most four rows strictly between its tips on I with J position before both its J tips, and at most four with J position after both. This is the five-path test using the free I gap and either intact J tail after activating this pair.

There is a monotone sublist containing at least a fixed fraction of the rows, up to an additive constant. Without an increasing triple we can partition into two decreasing lists by the increasing rank. Otherwise let a be the earliest first member of an increasing pair, b its last possible partner. Let d be the last second member of such a pair, c' its earliest possible partner. These letters denote row indices on I. Then \(c'\le b\), since otherwise both J positions for \(c',d\) would be strictly earlier than the position at a, giving the just-excluded two reversed ranges. Thus \([a,b]\) and \([c',d]\) cover \([a,d]\). The rows outside \([a,d]\) are decreasing. In either covering span discard the at most eight interior rows whose J tips are outside the J range, keeping its ends. Each remaining noninitial row makes an increasing pair with the first, so by the five-path bound it has at most four earlier remaining members with larger J tips. The list therefore splits into at most five increasing lists by decreasing rank. This proves the assertion without any arithmetical spacing loss at fixed e.

Keep a largest such monotone sublist at each pair. Summing their lengths controls the original count up to a constant factor and \(O(k^2)\). From here on orient each pair of bins so its retained sublist is increasing on **both** axes, allowing either relation to C. Call the sublist its spine. Write l for its size and assign to any position on either bin the rank equal to the number of spine tips up to and including that position. The ranks run from 0 or 1 to l. We omit spines with \(l<1000Q\), at cost \(O(k^2Q)\). Their ranks in other tests are not used.

## 4. Short paths at a spine

Call a site central if its rank belongs to \([l/10,9l/10]\). The next tests use actual paths, not necessarily members of the original matching.

**Same bin.** If a proper path of cost t has its two ends in one of the two bins, its rank displacement is at most \(t+10\). It suffices to prove this for \(t<l\), so the region fits. Otherwise replacing the one old interval frees more than \(t+5\) spine positions in its open interior. At most \(t+1\) matching paths meet the new path by vertex disjointness. Five untouched ones then enter the fully intact opposite bin, impossible. A single ring edge inside a bin has rank displacement at most one independently of this test.

**Opposite bins.** If one tip of a proper cross path of cost t is central, its rank displacement is at most \(100(t+1)\). Assume otherwise, so \(t<l/100\). Take one end on X at rank b and the other on Y at rank a with \(a<b\), naming the higher-rank side X. Among the indices \(a<j<b\), except for a possible tie and at most \(t+1\) paths meeting this path, take the first available spine path j. More than five remaining untouched paths have indices between j and b. Use the given path and j in an activation on X and Y, with the gap from j to the given tip on X unused and the Y gap from the given tip to j unused.

If the two orientations relative to C are opposite, this already makes one tour. If they are the same, the first change creates two circuits. Their portions on the rails are the X suffix with Y prefix and the X prefix with Y suffix, respectively. If b is central, take two further matching paths of indices strictly beyond b, avoiding any tie with the given tip and all intersections with the given path. There are enough by the central margins. They join these two circuits by cutting on the two suffixes. If a is central one may instead use two indices strictly before a and cut on the prefixes. Again there are enough, avoiding ties and intersections. Either correction leaves intact the Y portion from just beyond j up to the tips of the five untouched paths above. Those five paths meet the freed X gap and this intact Y segment, contrary to §2. This proves the bound, including when only the lower tip is central.

**A third bin.** Let K be any other bin. Consider all proper paths of cost at most Q from central X sites to K sites. If two sources differ by more than \(10Q+40\) in rank, they must have the same K target. Indeed, for different targets an open intersection produces a same-bin proper route by joining through the meeting and simplifying, impossible by the first test. Otherwise activate the two paths. If they split C, the untouched Y bin is on one circuit. One of the two exterior X tails is on the other circuit. That tail has at least \(l/10-2\) spine tips. Use two untouched spine paths from it to Y to join the circuits. At most \(2Q+2\) spine paths were blocked by the two input paths. The gap between the two X sources contains at least five untouched spine tips. They go into an intact portion of Y, because the Y tips used by the two guards were on the same side of all the intermediate tips by monotonicity. This contradicts §2, proving the claim.

Hence for each such target bin K we may either exclude a single interval of \(O(Q)\) ranks containing all these X sources, or record one K site that is the only possible target. Indeed if two sources are farther than twice the threshold, every source is farther than the threshold from at least one of those two. The same applies with X,Y interchanged.

## 5. Disjoint pairs of intervals with a common cut cover

On each spine take integer ranks in its central range. Remove all the excluded rank intervals from both sides in the third-bin rule. Let Z be the set of all recorded single target sites, of size \(O(k^3)\). Remove also each index of a matching row with a tip in Z, at most \(|Z|\) indices over all lists since the matching was globally disjoint. Thus we have \(O(k^3)\) stretches of consecutive ranks in total. Ignoring the noncentral ends costs only a fixed factor besides an additive \(O(k^2)\). The rank removals cost \(O(k^3Q)\).

In each nonempty stretch \([a,b]\) take the two rail intervals between ranks a and b, using their actual matched tips. The closed intervals over all stretches are disjoint. For two stretches on the same spine this is by their order. In a bin shared by two different spines, any overlap would put an endpoint of one interval in the other's interval. Its matched path has length at most Q and reaches a third bin at a target outside Z. Its rank in the containing interval would have been excluded, impossible.

Discard stretches with fewer than \(Q^3\) indices, at total cost \(O(k^3 Q^3)\). In a remaining stretch with u indices choose one rank in its first quarter and one in its last quarter, rounding inwards, so that the total number of sites of **both** rails within \(300(Q+1)\) rank units of these cuts, counted inside the stretch, is at most
\[
                     C_1 (Q/u)\,w ,
\]
where w is the summed number of sites of its two rail intervals. Such choices exist by averaging, since each site is counted at \(O(Q)\) possible cut ranks. Use the two intervals between the tips at these new cuts. They retain at least \(u/3\) steps in rank. The summed count of their end neighborhoods is \(O(n/Q^2)\) by the disjointness already established. This trimming charges only the inner neighborhoods in the new cuts, without assuming a bound on physical gaps between successive tips.

Work in F with protected sites removed. On each of the new pairs use all its sites outside Z and the two end neighborhoods as sources. A proper path of length at most Q from such a source cannot meet the cycle outside the pair except at Z. For the original bin or its partner this follows by §4 and the rank margins. For any other unprotected bin use the third-bin rule. The same applies to direct edges off the ring. A ring edge from an interior source stays in its interval.

Reach off-ring sites from the sources up to distance \(\lfloor Q/2\rfloor\), visiting no other C site. Reached sites for different pairs are disjoint, since otherwise a proper path between their sources of cost at most Q arises by taking a first meeting. Choose a positive level at most \(\lfloor Q/2\rfloor-1\) in each pair of minimum size, allowing an empty level. Their sizes sum to \(O(n/Q)\) by averaging. Induce on the pair of intervals and all sites reached through its chosen level. In these disjoint regions the cuts have a common cover of size
\[
                     O(k^3+n/Q^2+n/Q)
\]
by Z, the end neighborhoods and these levels. Indeed an off-ring exit to a C site outside the pair from the region would otherwise give a prohibited short proper departure. The two rails in a region need not be connected. Use just the connected component containing its first rail.

## 6. Paying the ranks by distances

Make each such component a separate physical component by erasing the crossing edges with the indicated cover as owners. The metric test is [Vivian 676 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/b47d83cb/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-676.md#1-a-summed-intrinsic-metric-estimate-on-disjoint-components), at one query per component between the two ends of its first rail. The number of queries is \(O(k^3)\), so their original distances in G sum to \(O(k^3 n^{1-20\beta})=O(n^{1-8\beta})\). The total damage labels including the common cover and all protected sites cost \(O(n^{1-\beta/50})\). Hence the sum of distances in the retained components is \(O(n^{1-\beta/150})\).

Split a shortest path for each query at successive visits to C. A piece is an actual rail edge or a proper passage. No C edge joins the two intervals, which miss the ends of their original bins by the central condition. By the first two rules of §4 each piece changes rank by at most 200 times its length. This includes long pieces: once their length is comparable to the full spine size the rank bound is automatic. The queried rank distance is at least \(u/3\). Thus the total of the stretch sizes u is \(O(n^{1-\beta/150})\). All earlier losses, including \(O(k^3Q^3)\) and \(O(n/Q)\), satisfy the same bound. This proves (1).

We have used compatibility of pairings only within each indicated price comparison. A switch and two auxiliary guard rungs at another cut need not be reusable on a later query. The proof excludes a large disjoint matching of bad prices. It does not count paths with shared tips by multiplicity.
