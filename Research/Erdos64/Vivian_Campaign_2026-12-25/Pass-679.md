# Pass 679 — four-sevenths metric transfer, shorter edits, and wider simultaneous reservations

31 December 2026 UTC. Mabel's written [four-sevenths deletion estimate, pinned 8ea4debc](https://github.com/EvanDashRust/Conjecture-Killers/blob/8ea4debc9a89174929a23a468ab43321dd62b53a/Research/Erdos64/work/astra63/four_sevenths_deletion.md) improves the previous aggregate signed-distance error. Her [shorter_three_lanes.md](https://github.com/EvanDashRust/Conjecture-Killers/blob/8ea4debc9a89174929a23a468ab43321dd62b53a/Research/Erdos64/work/astra63/shorter_three_lanes.md) consequently gives \(O(z+n^{10/13}\log^{10}(2+n))\) distance for a pair with three internally disjoint actual paths. Mabel then supplied the [original-step extraction](https://github.com/EvanDashRust/Conjecture-Killers/blob/8080c4902dc5cdef4c09fa990bb5ce1c3a021893/Research/Erdos64/work/astra63/original_step.md), which unlike my Pass 677 repeated differencing retains an original positive gain and loses only a squared logarithmic factor in count. Her [reserved progressions, pinned dff91826](https://github.com/EvanDashRust/Conjecture-Killers/blob/dff9182676a2b95daf3ebdb2fd82d1b832d1d232/Research/Erdos64/work/astra63/reserved_progressions.md) combines the large-edit alternative, original steps, and our fixed-pairing cube, to reserve many disjoint actual arithmetic progressions, each longer than the exterior edit bound.

This pass propagates the sharper signed estimate into the physical common-label metric, optimizes both the one-step and fixed-budget exponents, improves the allowed reservation volume on shorter cycles, and uses the new scales to give **more simultaneous long progressions on shorter cycles**. All deductions are written conditional on the cited signed and physical combinatorial theorems. There is still no absolute order ceiling or unrestricted dyadic capture.

## 1. Sharper owner-loss intrinsic metrics

Throughout G is a finite simple connected dyadic-free graph of order n<=2N (N the one-defect order minimum), z original sites below degree three. Delete vertices S and edges which are covered by owners O; let T=S union O, t=|T|. No bound on the degree or number of erased edges. In distinct residual components F_i of total order W choose at most one pair u_i,v_i per component, with original total distance Q=sum d_G(u_i,v_i). The new result is

    sum_i d_{F_i}(u_i,v_i)
       <= C [Q+z+ W^(4/7)(t+Q)^(3/7) log^18(2+W)].       (1)

For one pair in a component of order w there is a stronger specialization

    d_F(u,v) <= C [d_G(u,v)+z+w^(4/7)t^(3/7)log^18(2+w)].  (2)

If t=0 for the connected graph case, distance is exact; coincident terminals can be omitted.

Here is the precise substitution in [Pass 676 §1](Pass-676.md#1-a-summed-intrinsic-metric-estimate-on-disjoint-components). Each original shortest path yields actual excursions, and the greedy greatest-radius interval packing on its F_i-distance height gives pairwise disjoint selected volumes V_I over all F_i. Write M for the number selected; M<=Q,W. For a single pair the simple original geodesic can encounter at most two deleted-edge events per owner and each deleted vertex only once, so M<=2t (also M<=q). The total exterior excursion prices are <=Q. The height coverage is sum d_F <=Q+33 sum h_I. Small tests h_I<=sqrt(V_I) and the boundary charges for the other tests cost O(sqrt(MW)). For each large test take the actual local band, temporarily remove T, choose the simple quotient path through its real owner sites and nonowner components, with fixed real connector edges. Across all bands actual owners belong to disjoint volumes, so their fixed-edge cost is <=2t and at most M+t separate components are used. Every test's actual independent within-band passages close with its outside excursion to a simple cycle, so the total of signed excesses over the tests is <=Q+2t; no multi-band cycle is being assumed.

Restore all true incidences to T once in the union of all selected nonowner components (no added edge between separate components; missing non-T band-boundary incidences are counted). Original low count there before deletion is <=z+O(sqrt(MW)); order <=W+t and separately <=n. After deleting T these are distinct residual terminal problems. Use Mabel's new four-sevenths bound with aggregate parameter at most 1+M+2t and log factor at most \(O(\log(2+W+t))\). Then the sum of their distances, and thus sum h_I after paying connector costs, is

    O[Q+t+z+sqrt(MW)
      +(W+t)^(4/7)(1+M+t)^(3/7) log^18(2+W+t)].

If t+Q>=W, (1) is trivial by sum d_F<=W. Otherwise W+t<=2W and \(sqrt(MW)\le W^{4/7}M^{3/7}\) since M<=W; also t is paid. This proves (1); for (2), if t>=w use the trivial distance bound, else use M<=2t to pay the last term by the t factor. Thus common-label damage, not its degree-weighted neighborhood, remains the measured parameter at the improved exponent.

For a pair in any actual induced K of F whose cut is covered by k vertices on either side, delete the crossing edges with those vertices as owners. K becomes a component without deleting its inside cover sites. Formula (2) bounds its intrinsic distance by

    O[d_G+z+|K|^(4/7)(t+k)^(3/7)log^18(2+|K|)].

For disjoint regions sharing one cut cover, (1) simultaneously bounds one pair per region without repeating the common label bill.

**Two marks.** Apply the same aggregate substitution to [Pass 675 §5](Pass-675.md#5-two-compatible-marks-with-owner-covered-edge-erasures). If two marks are cycle-compatible in a residual component and q is one plus the actual distance between their endpoint sets, there is one actual simple common cycle of length

    O[z+n^(4/7)(1+t+q)^(3/7)log^18(2+n)].                 (3)

The minimum two-flow height coordinate uses edge subdivisions only in the abstract path calculation. Split its stationary intervals at any interior singleton owner height, drop and trim margins, keeping disjoint moving-rail pieces. As in the cited proof the number of intervals/labels is O(1+t+q), the lost rail length and boundary bill are \(O(\sqrt{n(1+t+q)}+1+t+q)\), and the real original-star loss is z plus that boundary count after restoring the common label set. If 1+t+q>=n the result is trivial from cycle length<=n. Otherwise the square-root and additive terms are paid by the new four-sevenths expression. The aggregate signed measurement and single physical cycle closure (suppressing the marked subdivisions) give (3). Adjacent marks on one real edge can use (2) after erasing that held edge and adding one owner endpoint. No three-mark short-cycle assertion is being inferred from two separately short choices.

## 2. Optimize the fixed edit inequality

Use [Mabel's polynomial-switches one-step test](https://github.com/EvanDashRust/Conjecture-Killers/blob/25154b82a43e93d0f0631efd56cdffd1da81c3e2/Research/Erdos64/work/astra63/polynomial_switches.md#2-a-single-edit-at-two-distinct-scales). A current actual cycle, or a ring of actual independent paths joined by formal links in its current pairing, has real length m'. Protect u sites including all prescribed edge endpoints and both ends of every formal link. Let D bound original G-distances between sites on each real tested path (or the actual cycle). Put

    L_n=log(2+n),  k=1+u+ceil(m'/g),  r=ceil(sqrt n),
    A=t+k^2(r+D),  delta=z/n+(A/n)^(3/7)L_n^18,

where g>=200 is the allowed old-edge budget. Let s>=1 be the minimum desired saving in each individual return or pairing switch.

**Sharpened one-step test.** Either there is an actual profitable edit dropping fewer than g old edges, avoiding all protected sites, in one of the same one-/two-/four-ear forms, with each individual return or switch saving at least s; or

    m' <= C s n delta^(3/14) L_n^18.                      (4)

Only real edges are charged. In a multi-path formal ring the current end pairing is respected by the one-ring edit; no price uses a formal link.

Proof: If delta>=1 or s>delta^(-1/2), the claimed upper bound is immediate (m'<=n, exponent 3/14<1/2). Else assume no such edit. The cited partition uses a same-bin proper return cost v giving displacement <=v+s, two inverted rungs with at least one short of cost sum v giving total within-bin displacements <=v+2s, and the four-jump obstruction with gaps>20r (s=o(r) since A>=r). No upper bound on an individual test-route length is needed: any successful saving already forces the inserted new length below the old budget. The source margins are 2r. Thus the O(k²) interval pairs have globally disjoint off-ring balls and one common cut-cover bill O(k²r+n/r), by [Pass 676 §§4–5](Pass-676.md#4-make-all-the-off-ring-neighborhoods-disjoint-at-once). Cut all the crossing edges with those cover sites as owners, not deleting the retained sites themselves.

Let P be the total maximum opposite-rail packing count, one per genuine region. By (1) the sum of measured within-region distances between one rail's ends is O(n delta): original ambient distances cost O(k²D), the common label/cut budget plus Q is O(A), and total physical order is <=n. Retain rungs of length <=Q_r=ceil(delta^(-1/2)), losing O(n/Q_r) globally by disjointness. Along the shortest measured paths, each same-rail piece of length v changes rank by at most v+s, and each opposite-rail piece changes rank by at most v+Q_r+2s+2 by counting inverted tips. The rank total bound gives

    P <= O(k²+n/Q_r+(Q_r+2s+3)n delta)
      = O(n sqrt(delta)).                                 (5)

As before each pair with opposite partners is tested in its genuinely connected component. Choose all separators of summed size P, restore the one-sided regions, and isolate them by crossing-edge cuts with the common owner cover enlarged by P. Apply (1) on each of the two separate side families. The distance sum is

    O[k²D+z+n^(4/7)(A+P)^(3/7)L_n^18]
       <= O(n delta^(3/14)L_n^18).

Indeed A/n <= delta^(7/3) <= sqrt(delta) when delta<1. The relaxed same-bin displacement test across successive visits to its own ring interval bounds its span by (1+s) times actual path distance. Add the protected sites and interval endpoints (O(k²+u), already paid). This proves (4). This proof is independent of the older cube-root error beyond the cited combinatorial partition.

### Many prescribed marks, stronger exponent

Suppose original low/damage counts O(n^(1-epsilon)), original applicable metric D=O(n^(1-lambda)). For an actual cycle take D from the original block theorem; paths can be used under the corresponding ambient-distance hypothesis. Put \(\theta=\min(\epsilon,\lambda,1/4)\), \(b=\theta/14\), \(g=\lceil n^{1-b}\rceil\), with O(n^b) marks. Then k=O(n^b) and \(A=O(n^{1-6\theta/7})\). Thus (4) at s=1 would bound m' by

    O(n^(1-27 theta/343) L_n^(153/7)) = o(g),

since 27/343>1/14. Therefore every such actual cycle of length >=g admits a strict shortening by fewer than g edges preserving the marks. Iteration keeps the marks fixed; the shared damage set does not change. All consecutive gaps, including the first from zero, in the common actual cycle lengths are <=g. This improves the earlier conservative small-power saving; it still does not make any specific power attainable.

### Improved fixed-budget supply and exact original-step bank

Use instead \(b=2\theta/5\), \(g=\lceil n^{1-b}\rceil\), \(l=\lfloor n^{b/2}\rfloor\), \(s=\lceil n^{b/50}\rceil\), on an actual cycle \(m\ge n^{1-b/50}\) with O(n^b) marks. Iterate the same one-step edit as in [protected iteration](https://github.com/EvanDashRust/Conjecture-Killers/blob/25154b82a43e93d0f0631efd56cdffd1da81c3e2/Research/Erdos64/work/astra63/polynomial_switches.md#4-fixed-budget-iteration), freezing both state interiors, holding the actual new pairing as formal links, and adding their endpoints to protected sites. All tested distances remain between sites on real subpaths of the original cycle, even after reversing portions. Uniformly through l steps,

    t=O(n^(1-b/2)),    k=O(n^b),
    A=O(n^(1-b/2)),    delta=O(n^(-3b/14)L_n^18).

The A bound holds because \(2b+b/2=\theta\le\lambda,\epsilon\) and theta<=1/4. Thus failure of an edit would give

    m' = O(n^(1+b/50-9b/196) L_n^(153/7))
        = o(n^(1-b/50)),

since \(9/196>2/50\). But \(lg=O(n^{1-b/2})=o(m)\), so each step succeeds. The union of private old and new supports has order and edge count \(O(n^{1-b/2})\). On restoring the actual choices the all-changed state works; either at least l/2 independent single returns or full switch rank at least l/2. [Pass 677 switch selection](Pass-677.md#4-improve-the-actual-fixed-budget-physical-supply-theorem) gives

    Omega(n^(b/4)/sqrt(log(2+n)))

independent groups of positive savings in [s,2g] on one actual simple cycle through the marks, with at most one fixed change. By Mabel's [original-step extraction](https://github.com/EvanDashRust/Conjecture-Killers/blob/8080c4902dc5cdef4c09fa990bb5ce1c3a021893/Research/Erdos64/work/astra63/original_step.md#1-finite-lemma), their positive total being <=n, we can recenter to obtain an exact progression of

    Omega(n^(b/4)/log^(5/2)(2+n))

independent increments of one of the **original** savings d in [s,2g]. Each new choice in the bank is a signed representation using O(log n) distinct original choices, and disjoint representations mean truly independent physical changes. This gives an improved supply threshold and a much larger fixed-budget count; the base and union remain within the same O(n^(1-b/2)) edge-change budget. It does not force the appropriate d modulo a desired power.

## 3. Improve the reservation volume exponent from 18 to 98/9

Use the setup of [Mabel's reserved arcs](https://github.com/EvanDashRust/Conjecture-Killers/blob/1f6658d6df9d625d28808596a02f9fd897b3c9ad/Research/Erdos64/work/astra63/reserved_arcs.md#1-holding-private-regions). Let C be an actual residual cycle length m, \(x=m/n\), \(R=D+\lceil\sqrt n\rceil\) with D bounding original G-distances in its two-connected original block. With L_n as above and absolute c small, B large, use

    W=c n x^(98/9) L_n^(-238),
    g_* = ceil(B m sqrt(R/W)).

Assume

    z<=c n x^(14/3) L_n^(-84),    t<=W,    g_*<=m/100.      (6)

The new powers are explicit, with fixed logarithmic losses. Under (6) reserve any h<=m/g_* private closed arcs with total region order <=W, with genuine simple paths in the fixed original boundary pairing (multiple arcs per region allowed with simultaneous disjoint choices). Their total price menu **cannot contain g_* consecutive integers**.

Proof: freeze the reserved regions by deleting all interiors and deleting the remaining edges of the regions at their retained endpoints, which are protected. Total damage count including this erasure is at most t+O(W), and all formal links hold the exact region pairings. Each later current ring when lifted with the initial reserved paths gives a simple cycle sharing one original edge; hence the same original-block D applies as in Mabel's proof. While its real length m'>=m/10 use (4) at s=1. Here k=O(m/g_*), \(A=O(W+m^2 R/g_*^2)=O(W)\). Thus

    delta <= O(c^(3/7) x^(14/3) L_n^(-84)).

The exponent checks are \((98/9)(3/7)=14/3\), \(-238(3/7)+18=-84\), and \((14/3)(3/14)=1\), \(-84(3/14)+18=0\). A failure bound from (4) is at most \(C c^{9/98}m\). Choose c sufficiently small. Thus the exterior strictly descends, in steps smaller than g_*, until below m/10, holding all reserved links. There is no extra damage per step because no later edit is frozen.

Let P be the largest dyadic at most m/2. If a reserved interval [a,a+g_*-1] exists, every price there is at most W by true path disjointness. The exterior starts at length >=m-W and descends below m/10, so it first crosses P-a in one step smaller than g_*. The needed correction is one of the reserved prices and gives one simple physical cycle through the fixed pairing, of length P. Contradiction.

The same grouping proof of [reserved arcs §§2–3](https://github.com/EvanDashRust/Conjecture-Killers/blob/1f6658d6df9d625d28808596a02f9fd897b3c9ad/Research/Erdos64/work/astra63/reserved_arcs.md#2-arbitrarily-scattered-unit-changes) now yields

    total unit-support count or summed separately available interval widths
       <= O((n/W) g_*)
       = O(m sqrt(R/n) x^(-49/3) L_n^357).                (7)

For the width assertion use supports of order at most W/2; the count can discard larger supports at O(n/W). Group the weight list along C into regions of weight <=W; group interval widths add freely in their original physical pairing. A separate interval reserve of width H permits the same bound on the sum of differences of disjoint supports of order <=W/4 where each difference is <=H+1, or on their full menu diameters if no successive gap exceeds H+1. This is the original overlap-and-adjacency argument with the new budget. When g_*>m/100 the expression absorbs the trivial total n if needed (take c small so W<=c m; rounding is harmless).

For example if z+t=O(n^(1-epsilon)), R=O(n^(1-lambda)) with lambda<=1/4, then for every sufficiently large actual cycle with \(m\ge n^{1-\min(\epsilon,\lambda)/100}\) conditions (6) hold. Bound (7) is \(O(m n^{-\lambda/3})\) for large n: \(1/2-49/300=101/300>1/3\), allowing the fixed log power. The previous corresponding reservation example used exponent 1/200 and volume x^18. This improves the relative long-cycle threshold despite polylogarithmic costs. It does not prove that any of these cycles exist in every large hypothetical minimum.

## 4. More simultaneous wide fixed-pairing progressions

Now apply the sharpened aggregate metric and new reservation scale to [Mabel's reserved_progressions.md, pinned dff91826](https://github.com/EvanDashRust/Conjecture-Killers/blob/dff9182676a2b95daf3ebdb2fd82d1b832d1d232/Research/Erdos64/work/astra63/reserved_progressions.md). We use its two alternatives from the actual rank-displacement bank argument, not a numerical subset-sum surrogate. The improved parameters below are separate from the b in §2.

Let \(\theta=\min(\epsilon,\lambda,1/4)\), \(b=\theta/8\), \(\xi=b/800\), \(m\ge n^{1-\xi}\) an actual residual cycle. Define

    g=ceil(n^(1-b)),       r0=ceil(n^(1-3b)),
    U=ceil(n^(1-b/12)),    q=floor(n^(b/24)),
    l=floor(n^(b/2)),
    Q_r=ceil(n^(b/140)),  p_*=n^(1-b/280).

For every sufficiently large n there is a real physical cycle C' differing from C by at most \(O(n^{1-b/24})\) edges, with q pairwise vertex-disjoint private regions, each of order at most 4U and meeting C' in at most four disjoint closed arcs. For each region we obtain a list of true simultaneous disjoint paths **in the exact pairing of its own arcs on C'**, with total prices containing

    a_i + j d_i,  0<=j<=K_i,
    K_i>=n^(b/13),  1<=d_i<=4g,  K_i d_i>=n^(1-3b).        (8)

All regions' choices are independently compatible on one simple physical cycle. The first price of every progression can be used in C'. This improves the previous simultaneous q and cycle-length threshold and still respects one physical outside pairing. Its proof follows.

### 4a. Iteration and the actual large-edit alternative

Freeze earlier reserved arcs exactly as in Mabel's construction: delete all their region sites other than named endpoints, erase remaining region edges, protect endpoints and use only bookkeeping formal links in their acquired pairing. During a new stage permit up to l large edits and hold both old and new interiors via the same current-pairing convention. The total persistent damage over stages is \(O(qU)=O(n^{1-b/24})\), and temporary within-stage edit damage \(O(lg)=O(n^{1-b/2})=o(U)\). Earlier protected sites are \(O(q)\), within-stage marks \(O(l)\), so there are \(O(n^b)\) bins of size <=g/100. Lifting the current ring with earlier actual regions gives a cycle sharing an original edge, since all changes cost o(m). D remains \(O(n^{1-\lambda})\), with lambda>=8b. The real length stays above m/2 for large n.

Use [Mabel's metric rank-displacement extraction](https://github.com/EvanDashRust/Conjecture-Killers/blob/dff9182676a2b95daf3ebdb2fd82d1b832d1d232/Research/Erdos64/work/astra63/rank_displacements.md#2-large-edit-alternative-at-one-step), modifying its numerical estimates only:

* Suppose no positive actual edit of the single-return/switch/double-switch types drops fewer than g old edges while each individual change saves at least r0. Same-bin displacements then cost at most their length plus r0; two inverted rungs their total cost plus 2r0. The two witnesses at separation >20r0 still yield the forbidden two profitable switches (each saves more than 18r0). Thus the unique-partner partition, with O(n^{2b}) pairs, H of size O(n^{2b}r0), source margins 3r0 and disjoint off-ring balls of radius floor(r0/2), gives a common K-cut cover O(n^{1-b}). Here n/r0=O(n^{3b}) and b<=1/32. These combinatorial facts are unchanged.
* In the actual disjoint pair regions, the aggregate distance cost (1) is \(O(n^{1-b/56}L_n^{18})=O(n^{1-b/60})\), since the common damage charge is O(n^{1-b/24}) and summed original distances O(n^{1-\lambda+2b}). The first exponent follows from \((3/7)(b/24)=b/56\). At most n/Q_r short-rung losses, together with the rank-displacement distance charge \(Q_r n^{1-b/60}+O(n^{2b})\), are \(o(p_*)\).
* If the sum P of partner maximum disjoint packings is at least p_*, the actual rank-displacement extraction in the cited §1 therefore gives total savings Omega(P). It selects real private supports in separated rank spans, also when rungs intersect. Every individual saving is less than r0 by the failed large-edit premise. Within a pair group consecutive two-lane switches in twos as in that proof, omitting at most one last switch per pair. The lost saving O(n^{2b}r0)=O(n^{1-b}) is o(p_*). Keep all independent single returns. These groups preserve the exact original end pairing of each channel and their total savings remain Omega(p_*), each group saving <=2r0.
* Otherwise use partner separators of total size P<p_*, restore the longer side in each pair, and apply (1) to their distinct induced regions with the common cover enlarged by P. Their distance sum is \(O(n^{1-(3/7)b/280}L_n^{18})=O(n^{1-b/700})=o(m)\), since \(\xi=b/800\). On each actual shortest route, split at its ring visits. Pieces costing more than half their span cover o(m) total length. The other proper same-rail returns cover Omega(m). The cited descending greedy selection of their index spans retains a fixed fraction of covered length; open interiors are private by the actual shortest paths and different disjoint regions. Each profitable return saves at least half its span and less than r0 by the failed large-edit premise. These are independent single returns on actual subintervals, with total saving Omega(m)>=Omega(p_*).

Thus at every step either a large edit with every individual saving >=r0 succeeds, or a genuinely private bank of groups with each saving <=2r0 and total savings Omega(p_*) is found. This uses the original rank-displacement geometry, including its actual intersection test, rather than identifying paths with rank intervals.

### 4b. If all l steps are large

The original protected iteration gives private single-return and binary-switch choices on the stage's initial ring, with all new states jointly forming one cycle. The old intervals are real and omit every earlier protected end. Total support order O(lg)=o(U), all individual gains in [r0,g].

Trim all earlier protected endpoints from the starting real portions. Break these runs greedily into consecutive block items of order at most floor(U/2), keeping each old interval uncut. Each old interval has size O(g)=o(U). There are \(O(n/U+q)=O(n^{b/12})\) blocks (empty runs ignored, no protection removed), just as in Mabel's construction. A reference outside strand can be cut in the interior of an abstract edge for the circuit calculation.

If at least l/2 are single returns, one block contains Omega(l/n^(b/12)) of them with their original two-end pairing. Otherwise the genuine binary-switch rank is at least l/2. Classify by the pair of old blocks carrying each switch's two intervals. Rank subadditivity over all rectangular blocks gives one rectangular restriction of rank

    Omega(n^(b/2-4b/12)) = Omega(n^(b/6)).

Its row/column label union has at least this principal rank, at most four physical blocks, and at most four outside strands (including any protected formal links on the old real portions; these carry no selected switch visit). Apply [Pass 678 (1)](Pass-678.md#1-statement-and-boundary-test). We get independent groups with one fixed pairing of their actual block ends, at least \(\Omega(n^{b/12}/\sqrt{\log n})\) choices. With fixed h<=4, its color constants are absolute. Use the whole selected blocks plus selected actual supports as a region, of order at most 2U+o(U)<4U. Every selection in the resulting independent cube, cut off from its same outside strands, consists of disjoint paths with one common boundary pairing and no other closed circuit. We may adopt this new pairing rather than the initial one.

All groups save at least r0 and at most 4g. Their full saving sum is <=n, because their simultaneous physical selection is one actual positive-length cycle in the lift. The original-step lemma retains at least \(\Omega(n^{b/12}/\log^{5/2}n)\ge n^{b/13}\) equal steps at an original positive price. The span is in particular >=r0. So (8) holds. Using its shortest price as the first price on the new reference changes at most O(U) edges in this stage, regardless of how many switches were fixed.

### 4c. If a smaller-edit bank occurs

Lift any previous large edits from this stage in their changed states with earlier reserves still held. The smaller-edit groups are private from their supports, and each group preserves its pair-channel original boundary pairing. The total savings Omega(p_*) are divided among O(n^{2b}) interval pairs, so some pair contributes Omega(n^(1-2b-b/280)). Take the whole intervals of that pair as original arcs of one region. Their order is O(g), and selected new passages have summed length at most the old length they replace because each change is strictly profitable. Thus the whole region has order O(g)=o(U), even if the channel neighborhood itself was large. All subsets are actual disjoint paths in the original pairing of this region's arcs; earlier formal links are disjoint from it.

Choose a dyadic class [a,2a) of individual group savings with maximal total. Its M terms satisfy \(M a\gg n^{1-2b-b/280}/\log n\), and a<=2r0. The original-step extraction yields at least \(M/O(\log^2 n)\ge n^{b/13}\) genuine equal steps of one original price. The span is at least \(M a/O(\log^2 n)>n^{1-3b}\) for large n. The step is at most 4g. Recenter at the first price. Stage change cost including earlier large steps is O(U). This verifies (8) in every stage and completes the induction with q disjoint regions.

### 4d. Fit the stronger reservation budget and state the actual obstruction

Write m'=|C'|~m, x'=m'/n. The new reservation volume and exterior cutoff of §3 satisfy

    W' >= c' n^(1-49b/3600) L_n^(-238),
    g_* = O(n^(1-lambda/2+b/180) L_n^119)
         = o(n^(1-3b)).

Indeed \((98/9)\xi=49b/3600\) and \((40/9)\xi=b/180\). The latter is small compared with lambda/2>=4b. Region order total \(O(qU)=O(n^{1-b/24})=o(W')\), arc count \(O(q)=O(n^{b/24})=o(m'/g_*)\), and original low/damage budgets meet (6). All the named boundary pairings are fixed in the final C', not the original C. It follows that their total menu misses at least one integer in every g_* consecutive integers. Every individual d_i must be >=2 (else one physical region alone supplies a forbidden interval).

For a largest step d with count K>=n^{b/13}, use at most \(s_0=\lfloor n^{b/40}\rfloor\) steps from each other region. Let A be their jointly attainable nonnegative increments. Then

    A mod d is a proper subset of Z/dZ.                   (9)

Indeed \(0\le A\le q s_0 d=o(Kd)\), since \(1/24+1/40=1/15<1/13\). If all residues occurred, the actual independent sum of A with the largest progression gives every integer in [max A,Kd], of width >g_*, contradicting the reservation result. The same reasoning allows an additional disjoint reserve with one fixed compatible pairing and translated span o(Kd), provided the enlarged region family still meets the reservation order and arc-count requirements.

The obstruction is a true modular failure in actual jointly feasible choices; it does not imply their step gcd exceeds one. In particular, it cannot be replaced by a bare assertion that a power is missed because all independent gains are divisible by one fixed integer.

Compared with Mabel's earlier statement, here \(q=n^{\theta/192}\) instead of \(n^{\theta/1000}\), and the cycle threshold is \(m\ge n^{1-\theta/6400}\) instead of \(n^{1-\theta/50000}\), with still a diverging separation between every progression span and the exterior edit bound. These are asymptotic fixed-power improvements under the same original ambient low/diameter hypotheses, not numerical verified cutoffs for a finite n.

## 5. Scope and controls

[Self-authored finite controls](check_pass_679.js) and [receipt](check_pass_679.txt) check the strict one-step, fixed-budget, and multi-region exponent inequalities at 42 representative positive epsilon/lambda scales, the reservation log balances, 1,000 finite descent crossings, and 1,348,123 exact finite same-pairing residue completion prices. These controls do not evaluate the signed theorem's constants or establish actual universal rank/long-cycle existence. The physical channel and switch controls from the earlier passes remain distinct. Alice's sharp three-return and two-cycle discoveries remain credited.

The four-sevenths local error now translates into appreciably stronger owner-damage, gap and joint progression scales. All of them still depend on the original order n or on the existence of a suitably long physical cycle, and the modular obstruction (9) is not yet a contradiction. No absolute upper order or circumference bound, unrestricted proof, confirmed counterexample or end-to-end Lean verification.
