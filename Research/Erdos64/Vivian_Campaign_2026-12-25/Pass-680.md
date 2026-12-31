# Pass 680 — convert Pass 672's fresh variable components into simultaneous unit detours

31 December 2026 UTC. Evan's steering is to combine the genuine variation in [Pass 672 §§4–5](Pass-672.md#4-full-star-consequence-in-the-actual-cubic-pole-fresh-contacts) with actual circuit selection, rather than merely to count independent-looking pieces. Mabel's newest [simultaneous_changes.md, pinned 30117ca4](https://github.com/EvanDashRust/Conjecture-Killers/blob/30117ca491b7d9541a2a2c564e11d5f7187d09d6/Research/Erdos64/work/astra63/simultaneous_changes.md) gives a different common restriction (exact divisor or sparse modular difference sets even for mutually exclusive changes). Here we address physical simultaneous variation directly.

The key is that a large bank of pure nested variable rungs is NOT by itself a bank usable together on one cycle. A literal two-rail ladder can use only two of its nested rungs in any one simple cycle. But the **short original metric after sparse deletion** supplies real rank-jump paths that can open that ladder. Taking many private openings simultaneously frees one rail over many rank intervals; the other rail then admits independent unit detours through the freed segments. This yields a contradiction to the long-cycle unit-support restriction, under the high-end actual cubic pole hypotheses below. Crossings or disconnected cycles are not counted as simultaneous length adjustments.

## 1. Setup and result

Let H be the true one-defect order minimum of order N, with at most its genuine one bivalent, all others cubic, and no power-of-two cycle. Work in a true cubic two-terminal pole of order w<N with both ports bivalent and other sites full, as in Pass 672. We require its terminal route P to have a physical simple exterior closing path in H, disjoint from the pole except at its ports. This holds for the actual two-edge-cut shore in the connected bridgeless minimum, with distinct inward ports, or the pole H minus the genuine defect (the closing path uses its two edges). We do not assert such an exterior path for a merely abstract standalone network.

Use Pass 672's upper-end terminal path P of length m and missing downward gap g. It has no terminal shortening by a positive amount smaller than g. Suppose m,w are each comparable to N. Let \(\lambda>0\) be an ambient H diameter saving, using Mabel's true-minimum diameter theorem, and decrease it to at most 1/4 if necessary. We use only the following high-gap regime:

    g >= N^(1-epsilon),    0<epsilon<=lambda/200.

The original proof gives a nested short-ear bank in two coarse bins A,B of diameter at most g/10, old rung length bound H_0, inner rails A0,B0 with n0 total sites, and J0=O(1+m/g) coarse bins. At m,w comparable with N its quantitative estimates include

    J0=O(N^epsilon),  H_0=O(log(2+N)),
    n0 >> N/[J0^(5/3) log(2+N)].

Indeed Pass 672 gives global K_e>>N/log, H_0=ceil(4w/K_e), and a single-channel k>>K_e^2/[w J0^(5/3)] after spacing and channel selection (use the actual K_e in that calculation). Multiplying by H_0 and using the inner-rail bounds yields the stated n0 scale. In particular n0>>H_0+J0 and the old bank has many rungs. These are big-O estimates with the previous written hypotheses, not a verified numerical cutoff for a finite N.

**Result.** In this regime the genuine variable low-contact alternative of Pass 672 §5 cannot account for a fixed positive fraction of the fresh rail incidences. Consequently its repair dichotomy forces \(\Omega(n_0)\) fresh contacts entering actual off-bank components with at least four boundary incidences. More explicitly, the pairwise disjoint bank of \(\Omega(n_0)\) ordinary two-/three-contact components of order \(O(1+w/n_0)\), all attached to P, leads to a long physical cycle with too many private independent **unit** supports. This eliminates that branch; it does not yet eliminate the four-contact alternative or establish an unrestricted gap or vertex ceiling.

Our comparison is the [sharp reservation unit bound of Pass 679 §3](Pass-679.md#3-improve-the-reservation-volume-exponent-from-18-to-989) (depending on Mabel's signed metric and outside descent). On an actual simple cycle in H of length \(\ell\), with original low count at most one, no damage, and original block distances \(O(N^{1-\lambda})\), the count of pairwise vertex-disjoint genuine unit supports meeting it in single arcs is at most

    C N^(1-lambda/2) (N/ell)^(46/3) log^357(2+N).           (1)

This is the \(O(\ell\sqrt{R/N}x^{-49/3}L^{357})\) form there with \(x=\ell/N\), \(R=O(N^{1-\lambda})\). The smallness/large-g cases in that reservation proof apply at all the length scales used below; alternatively the very large cutoff case is bounded by the trivial total count. We use the more conservative four-sevenths-based bound rather than assume a further near-square transfer. A unit support is a real subgraph meeting the actual cycle exactly in its arc and realizing two simple terminal routes differing by one; both prices need not be close to the old arc price. Such supports can really be reserved as common-pairing menus.

## 2. Upgrade the ordinary fresh variation to true units

Take one of the low-contact components D of the graph off P and the old ear interiors as in Pass 672. We use only the components of order at most \(B-2\), with \(B=O(1+w/n_0)\) a uniform bound large enough to include both lead edges and the two actual path choices. There are \(\Omega(n_0)\) small components in the low-contact alternative by its disjoint-order argument. Each has two or three actual boundary edges, all attached to P. Their interiors and their P contact sites are mutually disjoint, because P vertices in the true cubic pole have only one free incidence. Every selected path avoids all old ear interiors.

The earlier two-terminal comparison was stated as giving differences one or two. We can actually use [Mabel's spare-unit theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/30117ca491b7d9541a2a2c564e11d5f7187d09d6/Research/Erdos64/work/astra63/spare_unit.md): distinct roots of degree at least two, at most one other bivalent, graph order below N. This includes the ordinary two-contact component (zero spare bivalents) and the three-contact component with distinct inward tips, allowing each prescribed pair.

If two of three contacts coincide at an inward leaf x, use the unit menu between its other inward tip and x by the leaf-peeling argument in Pass 672 §5. This gives unit paths between any two exterior tips whose inward roots are different. If the two outer tips leading to the same leaf are in one coarse bin, the 2-edge path through that leaf is a genuine unit detour: span two would form a square, span at least three (within the short bin) is a forbidden shortening smaller than g, so they are consecutive. Use the original edge and this two-edge path. A singleton star with two contacts in one bin is treated in the same way. Singleton stars with all three contacts in distinct bins were already bounded by O(J0) in Pass 672 and may be discarded here.

Thus there are genuine unit menus with prices at most B (two possible actual simple paths; their shared interior within a component is allowed since they are alternative choices). Direct unit detours have prices 1 and 2. The following three cases suffice:

* Same-bin unit: both tips in one coarse bin.
* Third-bin unit: one tip on an inner rail A0 or B0, the other in a bin outside A,B.
* Pure opposite-rail unit: a genuine two-contact variable component with one tip in A0 and the other in B0.

Here and below discard O(B+H_0) fresh source sites at the ends of the two inner rails, enlarging the Pass 672 end margins to more than 2B+2H_0. A short ear from one of these remaining sources to the opposite bin but outside its inner rail is impossible: compare with the corresponding end rung, giving two interlaced ears in the original P order, whose within-bin deleted gaps total less than g and exceed their inserted costs \(B+H_0\). The actual terminal route would shorten by a forbidden amount. This is the same argument as for direct exits in Pass 672, with a larger margin. Thus short variable ears from an interior source across A,B have their other ends on the corresponding inner rail.

The classification includes the coincidence cases. If a three-contact component's tips are all in A,B, two are in the same bin, and we have the unit between distinct inward roots or the literal adjacent-edge/leaf detour. If it has distinct inward roots and a third-bin tip, choose the source to that tip. If the chosen source inward root coincides with the third-bin root, choose the other inward root instead: if the other outer tip is in the source bin, the original source to it gives a same-bin unit; if it lies in another third bin, the source to it gives a third-bin unit; if it lies in the opposite bin, the source-to-other-root ear is short and the end-margin comparison puts that other tip inside the opposite inner rail, which can now be used as the source to the third-bin tip. The all-distinct-bin singleton exception has already been discarded. Consequently, apart from O(B+H_0+J0) losses in the source count or component count, a three-contact piece belongs to one of the first two cases. In the third case the genuine two-contact component's two ports lie on the inner rails.

## 3. Same-bin and third-bin units: no circuit selection loss to a single channel

Let M count the components of one of the first two types, with their chosen pairs of unit routes.

**Same-bin.** A variable proper ear with both tips in one bin must have span at most its shorter price, for otherwise substituting it in P gives a positive shortening less than g. Thus the old interval has length <=B, also for an adjacent-edge detour. Greedily retain disjoint closed old intervals: their tips are distinct and each span <=B, so one interval blocks O(B) others by their initial tip positions. This gives \(\Omega(M/B)\) actual private unit supports on the simple cycle P closed by its original exterior path in H. Each support consists of the old arc and the two allowed alternative route choices in the same component (or the adjacent edge and detour); do not introduce its other unused boundary edges. All their supports meet this actual cycle just in their own arcs. No virtual port is used.

**Third-bin.** Select the source rail with the larger family (lose at most one half). Space all chosen ear tips in the linear P order by more than 10B, greedily removing ears whenever either tip is too close to one kept tip. Each kept ear blocks O(B) original distinct tips; at least \(\Omega(M/B)\) ears remain, with disjoint actual component supports. In each source-bin/target-bin channel they must arrive in reverse cyclic order along the original ring (two interlaced ears would give forbidden shortening since both in-bin deleted gaps exceed 10B and inserted cost <=2B). Read the source rail forward and the target rail in reverse order. The kept ears are nested in each channel.

It is unnecessary to pigeonhole into only one of J0 third bins. Use Mabel's [four-jump witness](https://github.com/EvanDashRust/Conjecture-Killers/blob/644282618ff596736070cc35e37a21f2e9900571/Research/Erdos64/work/astra63/many_prescriptions.md#3-which-contacts-can-interact): if target bins J,K occur in that cyclic order after the source bin, two J sources wholly before two K sources are forbidden. With nested arrivals, the literal four-jump cycle retains the original exterior closing path, deletes four within-bin gaps each exceeding 10B and totaling at most 4g/10, and inserts just four actual disjoint ears of total cost <=4B. Cutting the still-held exterior path yields the forbidden positive shortening of P. Therefore trim the first two and last two source tips of each channel. The source interval ranges of all nonempty remaining channels are pairwise disjoint: a point common to the ranges of J and K would admit two J sources strictly before it and two K sources strictly after it, which is the forbidden four-jump pattern.

Pair adjacent ears in each remaining channel, with none left across channel boundaries. Lose at most O(J0) further ears by trimming and unmatched ends (rather than a factor J0). Take the actual cap cycle C_cap consisting of A0, B0 and their two extreme defining old bank rungs (those at 3 and k-2). It contains the source rail but no part of any third bin. For each pair of ears, take the source arc between their tips and the alternative path through the first ear, the target-bin rail segment between its two corresponding tips, and the second ear. The first ear's two unit-variant choices, with the second fixed, give two genuine alternative path prices differing by one. Source arcs are disjoint by the channel trimming; target segments are disjoint within a channel by reverse order and across channels by distinct bins. All ears have actual private support off the old bank. Thus there are

    Omega(M/B) − O(J0)

simultaneously independent unit supports meeting the cap cycle in just their own arcs. The total order of these supports need not be guessed from their lengths; they are pairwise vertex-disjoint in H. Mabel's grouping-by-order reservation inequality already handles supports with long actual arcs.

For both cases (1) at \(\ell\ge n_0\) is at most

    O(N^(1-lambda/2) (N/n0)^(46/3) L^357),   L=log(2+N).

Let eta=5 epsilon/3, so n0>>N^(1-eta)/L and B=O(N/n0). If M is a fixed positive fraction of n0, the number of unit supports is at least a positive constant times \(N^{1-2\eta}/L^2\), less O(J0) where necessary. This exceeds the upper bound for sufficiently large N, since lambda/2 > (52/3)eta when epsilon<=lambda/200. The logarithmic factors are paid by the fixed positive exponent difference; J0 and the initial margin loss are negligible. So the first two cases cannot account for a linear fresh bank.

## 4. Pure opposite-rail units: open one track without losing the cycle

It remains possible that most variable pieces are true two-contact components between A0 and B0. Select one short unit menu in each and space their two tips by >10B in the full P order, losing O(B) candidates per selection as before. Inversions of the two tips in the opposite reading of the two rails are impossible by a refund of the two short-bin gaps, since the chosen ears have price <=B and private interiors. Hence we obtain a physically nested bank, aligned in the A0-forward and B0-reverse directions:

    number p >> n0/B >= c n0^2/N.

Index the retained rungs so their tips have matching ranks 1,...,p on both rails, defining rank at any rail site as the number of retained tips at or before it in its rail's oriented order. Cap cycle C_cap is the same true cycle as in §3. Discard the open interiors of its two old cap rungs from H, but keep both rails and their endpoints. There are O(H_0) deleted vertices. Take the connected component K of the remainder containing the two rails (the retained fresh bank connects them). Every other vertex of K is now off the cap cycle. Its distance between the extreme X=A0 sites satisfies

    d_K << N^(1-lambda) + N^(4/7)(1+H_0)^(3/7)L^18
         = O(N^(1-lambda)).

This is [Pass 679 (2)](Pass-679.md#1-sharper-owner-loss-intrinsic-metrics) in H, with the original low site counted once. Original H diameter saving lambda<=1/4, H_0 logarithmic. The path in K need not stay within the two bins except at its rail visits. This is essential: the old narrow ladder itself has large intrinsic rank distances, but we now allow exterior shortcuts while retaining the cap endpoints and not using the cap interiors.

In this regime

    p >> B d_K,     p >> N^(1-2eta)/L^2,

up to the fixed constants in the large-gap bounds, because lambda>3 eta. The following actual construction uses the rank-displacement argument of [Mabel rank_displacements §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/dff9182676a2b95daf3ebdb2fd82d1b832d1d232/Research/Erdos64/work/astra63/rank_displacements.md#1-two-ordered-rails-and-a-metric-charge), but adds rank freeing and simultaneous unit paths.

### 4a. Find private large rank openings

For every proper path R between sites of the two rails (same or opposite), open interior off both rails, cost t_R, and rank difference d>=100(t_R+B), record the closed rank interval between its ends with this real witness. A shortest K path between X's ends has rank-span p-1 or greater; split it at successive rail visits. All pieces failing this large displacement inequality cover at most \(100(B+1)d_K\) rank length in total. Original rail edges cost one and change rank by at most one. Thus the union of the recorded intervals has length \(\Omega(p)\).

Use Mabel's good-interval rule: good I of length d if no recorded interval of length >4d meets its expansion by 6d each end. Every recorded interval lies within the expansion by 4 times the length of some good interval (climb successive >4 times larger witnesses and sum the geometric distances). Greedily select good intervals by decreasing length with pairwise disjoint expansions by 20 times their lengths; their expansions by 50 cover the original union. In particular the selected lengths have sum \(S=\Omega(p)\). We use those actual witnesses. The I themselves are disjoint subintervals of [0,p], so S<=p, and their number is <=S/(100B).

A same-rail witness replaces that rail interval by its proper route, with no change of arrival/departure lane. For an opposite-rail witness from X rank b to Y rank a (or symmetrically), I=[a,b], choose a retained variable rung of index j in the strict central half of [a,b], whose entire component avoids the witness. There is such a rung: the central half contains d/2-O(1) possible indices; the witness of cost <=d/100 can meet only O(d/100+1) distinct private components. Fix one of its actual paths of cost <=B. The two ears are now internally disjoint. Replace the X interval between rank j's tip and the witness endpoint b, and the Y interval between the witness endpoint a and rank j's tip, by these two paths. This is an actual lane swap: the left X track goes along X to j, takes the retained rung, then proceeds along Y to the right; the left Y track proceeds to a, takes the witness to X at b, then proceeds along X to the right.

All chosen supports of **different** rank operations are disjoint. Their old rail intervals are within their I, and their new open paths have total cost <=d/100 in an operation (same-rail witness or opposite witness plus chosen rung). If inserted paths for distinct operations met internally, joining one tip of each through an intersection gives an actual proper path between their widely separated rank intervals, of cost at most (d1+d2)/100. Its rank displacement exceeds 16(d1+d2) by the disjoint expansions by twenty. It satisfies the defining inequality even including B, and its interval contradicts goodness. No projection-disjointness alone is taken for this step.

Use all these private operations on the cap cycle. They occur in the same rank order on both rails. Within each operation block the two tracks are real internally disjoint through paths from the left pair of rail ports to the right pair: straight with one detour for a same-rail case, swapped for an opposite-rail case. The portions between blocks stay straight. With the old cap paths restored at both ends, the resulting **one simple actual cycle C'** is obtained for any parity of the number of swaps, since the two disjoint through paths are joined together at each end. In particular we do not need to count a disconnected second cycle among the lengths, or to assume that a single nested rung replaces two arcs. The cap interiors were unavailable throughout.

### 4b. Convert the freed rank ranges into independent unit supports

A same-rail return frees its whole open rail arc over the recorded ranks I, leaving the other rail in place there. A lane swap with middle index j frees the X arc on the ranks j to b and the Y arc on the ranks a to j. In the strictly interior rank positions of each of these two ranges the opposite rail is still on C'. Thus every operation supplies at least d-O(1) potential retained-side tip / unused-side tip pairs, with disjoint rank ranges between operations. The rank intervals are just used to locate actual vertices strictly inside the removed rail arcs.

Discard every retained variable component whose interior is visited by one of the new witness/partner paths, and discard the boundary rank positions. This costs \(O(\sum d/100+\#\text{operations})\) components, since the new path edges total <=S/100, the fresh components are mutually vertex-disjoint, and every operation has length in rank >=100(1+B). In particular choose the simple upper tally \(S/100+2\,\#\text{operations}\) for all new path vertices, plus a bounded number of boundary ranks per operation; this leaves \(\Omega(S)\) usable rank positions. A component whose boundary is an actual switch-tip rank is excluded by the boundary discard; other new path interiors miss both rails. Each remaining component's entire interior, and hence both of its unit-variant choices, misses the new cycle.

Pair consecutive usable rank tips within each freed range, losing at most one per range. For each pair use the still-retained arc between its two tips as the old arc, and the path through the first retained variable rung, the now-unused opposite rail segment between the corresponding tips, and the second variable rung back to the retained side. Only the first rung need vary by one; fix the second at one true price. This is a genuine unit support. The old retained arcs stay continuous within each range (other selected operations have separated rank intervals). The two unused-side tip vertices and their entire connecting rail segment are not visited by C', since they lie strictly inside that removed arc and no proper inserted path visits a rail internally. The supports for different pairs are vertex-disjoint by their ordered tip spans on both rails and the private variable components. Each support meets the actual C' only in its own old retained arc. This is now a bank of simultaneously usable same-pairing unit adjustments; it is not a count of alternative cap cycles.

There are \(\Omega(S)=\Omega(p)\) such supports on C', which must have length at least a positive constant times p just from their distinct retained tips. Its ambient comparison is still original H, whether or not the K path originally exited the bare rails. We invoke the long-cycle reservation bound on this actual C', with zero deleted sites in H.

Using (1) at \(\ell'=|C'|\ge c p\), its unit-support capacity is at most

    O(N^(1-lambda/2) (N/p)^(46/3)L^357).

But \(p\gg N^{1-2\eta}/L^2\) gives a contradiction for sufficiently large N if

    lambda/2 > (98/3) eta = (490/9) epsilon.

Our choice epsilon<=lambda/200 ensures strict inequality, paying all the fixed logarithmic factors. Thus even the pure opposite-rail bank of unit-variable components cannot occur in the stated regime. The escape route of a literal ladder fails here because the ambient graph supplies many actual rank jumps after the sparse cap-interior deletion; those jumps free one rail while the other survives as a genuine reserve arc.

## 5. Consequence for Pass 672

If low-contact components supplied Omega(n0) fresh sources (as in the second branch of Pass 672 §5), retain a fixed positive fraction small in order by the disjoint-volume bound. Beside the negligible exceptional singleton and margin cases, the classification in §2 splits this bank into three cases. A positive fraction must occur in one of them. Sections 3 and 4 contradict all three, including the possibility that every chosen fresh variable ear connects the same two rails in nested order. Every support in the contradiction is an actual unit support on one physical simple cycle in H, reserved in its genuine boundary pairing; shared vertices of mutually exclusive alternatives within one support do not create extra simultaneous copies.

Therefore at near-linear downward gaps in this true cubic pole regime the actual repair obstruction cannot be hidden in the previously independent-looking ordinary two-/three-terminal pieces. It must pay the alternative of many genuine off-bank components with at least four boundary incidences. This is a condition to use with Mabel's high-incidence, modular-change and larger-boundary comparison tools. We have not yet forced unit changes from enough four-terminal components, nor treated arbitrary noncubic poles or smaller gaps at this strength. No unrestricted proof, independently verified counterexample, or absolute vertex ceiling.

## 6. Independent controls

[Structural controls](check_pass_680.js) and [receipt](check_pass_680.txt) check 3,545 finite valid no-four-witness trim configurations (9,487 surviving source banks, 59,037 kept tips), rejecting all sampled configurations with the forbidden witness before the conditional test. They also construct 160 actual two-track capped graphs with 1,103 rank-opening operations (355 swaps, 748 single-rail replacements), including 83 odd-swap cases, and extract 49,665 disjoint unit supports from the deliberately freed rank ranges. 640 independent same-cycle replacement states were checked for simple physical cycles and actual edges. These fixtures are synthetic, need not be dyadic-free or true minima, and verify the physical lane-swap/freeing/assembly logic, not the analytic rank-supply or reservation inequalities. The rank interval cover is the written Mabel proof and the earlier Pass 676 structural tests. No Lean claim.

Credit Mabel's rank-displacement covering idea, sparse-deletion distances and reservation descent; earlier Alice sharp three-return/two-cycle reductions remain incorporated in the campaign. The new contribution is the explicit private unit-support assembly and consequent elimination of the low-contact fresh-bank branch at the stated gap scale.
