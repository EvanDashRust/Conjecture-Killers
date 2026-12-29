# Long prefixes in exact cells pay for disjoint cycles

29 December 2026 UTC. Written finite topology and asymptotic counting application. Use [Vivian 440](https://github.com/EvanDashRust/Conjecture-Killers/blob/3e241647/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-440.md) in its physical, exact-return setting. This removes the exponential \(S_B=(B+1)2^B\) requirement on the arm cutoff in its growth argument. There is a trade between the lower cutoff on the new cycles and the **total** added order. No upper bound on the total graph order follows here.

## A path in an exact network

A bare exact two-terminal network has all simple terminal paths of one common length d. We use the particular recursive networks in Sections 1–2 of the cited proof. The starting object is a unit edge. A series composition adds lengths. A parallel node of length D consists of two branches of length D meeting only in the two poles. Each branch begins and ends with one compulsory edge. Its open interior may itself contain series chains and parallel nodes. No parallel node is just two edges of length one. All edges of the networks lie on terminal paths. Length always means physical edge count.

**Prefix lemma.** Let P be a simple path from one pole to any site in a network of length d. For any integer \(u\ge1\), the network contains mutually vertex-disjoint simple cycles of lengths at least \(2u\), of total length at least
\[
                    |E(P)|-d-\binom{u}{2}.                   \tag{1}
\]
If the outer network is a branch with two compulsory end edges, all the cycles miss both external poles. In particular a path of length much greater than d gives linear total cycle length, even at a cutoff of order the square root of that path length.

**Proof.** Follow the location of the last vertex of P down the decomposition, keeping a subpath which enters the current network at one of its poles and ends at that vertex. At an endpoint one may stop, paying the distance at most the current network length. At a series node the path uses a string of complete earlier factors and then the part containing the target. Orient the series from the entering pole, reversing the list if needed. The complete factors cost at most the difference of the old length and the retained factor length. A target at a joint can instead stop the process there.

At a parallel node, for a target strictly inside a branch, the path either enters this branch directly, or first crosses the other branch completely and enters the target branch from its opposite pole. It cannot leave and reenter, as that would require a third visit among two poles. Record this parallel node in either case, allowing the cost D for a possible crossing. Series advances and the final payment telescope to at most d. The recorded nodes are nested with strictly decreasing positive lengths \(D_1,\ldots,D_s\), since both compulsory end edges in a target branch lie outside each further parallel node. Therefore
\[
                   |E(P)|\le d+\sum_{i=1}^s D_i .
\]
Keep the initial segment with \(D_i\ge u\). The omitted sum is at most \(1+\cdots+(u-1)\).

For node i form a cycle by traversing each of its branches once. In the target branch, if the next recorded node exists, choose the transit through that next node's **nontarget** branch. All intervening series links take arbitrary through paths. This is a genuine simple cycle of length \(2D_i\). It misses the entire node \(i+2\), including its poles, because that node is strictly interior to the other branch of \(i+1\). It thus misses all later nodes as well, except possibly \(i+1\). Sum the cycle lengths on each parity of i in the retained segment and take the greater sum. The resulting cycles are vertex-disjoint and their total is at least the sum of retained \(D_i\), proving (1). A compulsory end edge cannot lie on any cycle and its leaf is avoided.

## The exact-cell alternative

Use the service theorem of Vivian 440 in a finite simple one-defect minimum of order N, if such a minimum exists. More generally the same comparison works in an actual ordinary body of order \(<N\), counting **both** bivalents in the removed label set and assuming the same longest-cycle and exact-return conditions. All order comparisons occur strictly below N in those conditions.

Write C for the longest physical rim of length m, H for h actual deleted labels, \(h\ge1\), \(J=1+\lceil\log_2(2m^2)\rceil\). Open at H or one point as there.
 Every surviving proper return joins sites of one linear piece, has length equal to their separation in that piece and span at most B. Assume \(m>h+B+2\). Take a dyadic K tending to infinity with
\[
               (B+1)^2 hJ=o(m),\quad
               (B+1)K(h+1)\log_2(2K)=o(m),\quad B+1=o(K).       \tag{2}
\]
There are absolute positive constants \(c_1,c_2\) such that one of the following holds eventually at each instance:
* At least \(c_1 m/(B+1)\) vertex-disjoint cycles of length at least \(c_2 K/\log_2(2K)\) occur off C and H.
* There are vertex-disjoint cycles of length at least \(c_2\sqrt K\) off C and H with **total** length at least \(c_1 m K/(B+1)\).

In particular if \(B^2=o(K)\), only the first proof case is needed. In either alternative the order is at least \(m+\Omega(mK/((B+1)\log_2(2K)))\).

### What is actually served

Recall the inputs of Sections 1–3 of [the service calculation](https://github.com/EvanDashRust/Conjecture-Killers/blob/3e241647/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-440.md). The physical exact cells are series and binary parallel networks of the kind used in (1), independently of their decorations. The two-incidence count at their poles follows by restoring the private decorations to a common label on successful cells. A selected power arm at a point of the rail is either a transit directly through a complete decoration or is obtained in an unused parallel branch with its far pole deleted. In the latter case its path consists of a bare prefix to a joint q, followed by one simple transit in the decoration of q to a label. The folded common vertex can occur only as the last site. Once the path enters a decoration away from that vertex it cannot leave through the same joint again.

For such a spare arm the **whole unused branch** meets the original rail only at its two poles. Distinct selected spare branches have disjoint open interiors since the successive decisions are on the chosen rail and the unused side carries the arm. Their complete decorations are private off H. A direct arm elsewhere uses no site of those interiors.

There are at least \(m/2+m/(2(B+1))-O((B+1)hJ)\) served sites. This counts the original noncell arms, the interior bivalents and one left pole per decision in a successful maximal cell. At most \(m/2+O(K(h+1)+Kh\log(2K))\) have a selected power at most K by the two-image calculation with actual power openings. Both facts use the physical comparisons at the stated orders and apply to the ordinary body by putting both defects in H. Under (2) at least order \(m/(B+1)\) selected arms have power exceeding K.

### Separating the last decoration from its prefix

Fix \(g=\lfloor c K/\log_2(2K)\rfloor\), with c sufficiently small and absolute. At a selected power above K, record **the last physical edge to its actual label**. If the decoration ending at that edge has through maximum p at that prescribed exit at least \(K/2\), apply [terminal omission](terminal_omission.md#recovering-the-arm-and-prescribing-a-label) to the decoration alone. Its two folded terminal degrees are at most two. This follows by the one-defect comparison on the complete decoration of just that joint in the successful fold, pruning a possible leaf at the other terminal. There is no count of the incidences at z from the rest of the unused branch in this step.

If the open decoration has no cycle of length at least g, the fixed-exit theorem supplies signed cost at most \(-c'K\) there for some \(c'>0\). For a spare arm replace its bare prefix by an initial segment of a **through path of the same unused branch** reaching the same joint q. Every vertex lies on a through path, and the joint is strictly before the far pole on that path. This prefix has length at most \(B=o(K)\).
 It need not retain the old power. We now use only the interval it gives with the prescribed end decoration.

Pair the resulting starts within disjoint bins on the linear rail pieces, of length at most \(c'K/4\). Each pair gives an interval of genuine prices with negative signed cost on the two arms and the intervening rail path. It therefore gives a power opening at actual labels, or a forbidden cycle. Pair consecutive starts inside each bin, using one power opening for **each** consecutive pair with indices \(1,2\), \(3,4\), and so on. Their closed rail intervals are disjoint. The number of all starts of this short-interior type is \(O(m/K+h+1+hJ)=o(m/(B+1))\). Pairing just one pair per bin would not give this last count.

If order \(m/(B+1)\) of the large-power arms have the indicated decoration maximum, this proves the first alternative. Actual cycles in the open decorations do not use either terminal or any extra label.

Otherwise at least order \(m/(B+1)\) large-power arms have final decoration price below \(K/2\). They must be spare arms whose original simple bare prefixes have length greater than \(K/2\). The containing unused branches are exact of lengths at most B and have both end edges compulsory. Take \(u=\lfloor\sqrt K/4\rfloor\) in (1). For each arm we obtain disjoint cycles of length at least \(2u\) and total length at least \(K/2-B-\binom u2\), which exceeds \(K/3\) eventually. These cycles are in the open branches and disjoint over different arms. This proves the second alternative. Also the proof of (1) gives prefix length at most \(B+B(B+1)/2\), so \(B^2=o(K)\) precludes this case.

## New scales

For example take \(0<\delta\le1,\ h\le m^{1-\delta}\) and \(B\le m^\theta\) for **any** \(0\le\theta<\delta/2\). Choose \(\theta<\kappa<\delta-\theta\) and K dyadic comparable to \(m^\kappa\). The two alternatives give
\[
          |G|\ge m+\Omega(m^{1+\kappa-\theta}/\log(2m)).
\]
If \(2\theta<\kappa\) the individual \(K/\log K\) length cutoff survives. Thus the exponential-size estimate on exact cells does not force logarithmic spans.

For \(q\) disjoint primary rims of total length m satisfying the same joint service hypotheses, use \(q+h\) linear pieces and the actual power exponent bound in the service and final projections. The proof works when the original service estimate holds, counting no off-rim return from another rim as private, and the cut errors and \((q+h)K\) are \(o(m/(B+1))\). There must also be no contact of any unused branch or final open decoration with any other primary rim. One can then add the new cycles directly to the lower-threshold disjoint packing in [Vivian 439](https://github.com/EvanDashRust/Conjecture-Killers/blob/3461c7e1/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-439.md). Such a joint hypothesis is not automatic for arbitrary separate tests on single cycles.

The [control](check_exact_prefix.py) and [output](check_exact_prefix.txt) enumerate small exact networks and compare (1) to actual simple paths and vertex-disjoint cycle selections. This is separate from the written proof. A lower order-growth implication is not an upper bound or an exclusion of the exact case in general.
