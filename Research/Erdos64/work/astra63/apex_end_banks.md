# A changing entry to the actual deleted vertex

31 December 2026 UTC. This uses [the relative-saving matching](strong_apex_matching.md), a local positive subset-sum theorem, and both real rails of a nested list. The original longest path is available in a through test. At one **end** of a passage to the deleted vertex there is an additional spare rail for changes that could be impossible on a through test. A later calculation uses both types of menu at different occurrences.

## 1. Data and conclusions

Keep the notation of [the matching statement](strong_apex_matching.md#1-setting). Assume in addition
\[
                  V\le b^{2-\eta},\qquad
                  1\le g=\gcd(K)<2000 .
\]
Here \(0<\eta<1/4\) is fixed and b tends to infinity. Our conclusions have fixed powers of logarithms. Write \(\mathcal L\) for any common scale between \(L/10\) and \(10L\), with \(L=\lceil\log_2(4+V)\rceil\), and use \(\mathcal L\) as L in the **conclusions** below by leaving slack in the exponents. Equivalently a common logarithm can replace L when comparable within these factors. We prove the following for all sufficiently large instances under the sequential hypotheses.

There is a dyadic S with \(b^{\eta/3}\le S\le b\).

* On the through path P we have independent substitutions, each saving a positive integer at most \(2S\), with summed savings at least \(b/L^{180}\). In particular let X consist of zero and all changes of sign **negative** from individual specified S-scale substitutions. For X we may use every matched S-scale substitution individually, including overlapping spans, but use only one member of X at a time. Thus \(X\subset -K\cap[-2S,0]\).
* A reference traversal between the terminals, of length \(b'\in b-K\), has a station with an arm to y, otherwise missing that traversal, of power cost \(p\le b\) satisfying \(2^{\nu_2(g)}\mid 2p\). Thus \(2p\bmod g\) recurs among arbitrarily large powers. The arm has no intermediate y visit. The two separate accesses along the reference prefix and suffix followed by this arm are genuine.
* Choose the direction so one obtains the following extra costs **on the prefix access**, keeping this arm. For a positive integer \(d\le b\) the possible increments include every multiple of d in an interval of length \(S L^{500}\) inside \([0,b L^{510}]\). Simultaneously on that access there are \(R=\lceil L^{80}\rceil\) independent extra menus \(U_j\subset[-10S,10S]\) of increments, each containing zero, with
\[
                      |(X-U_j)\bmod d|\ge d/L^{60}.              \tag{1}
\]
Only the first assertion uses the through path. In particular X and the prefix access are not jointly required at a single occurrence. Signed differences in (1) will be used only for counting. If \(d<2000\), we may take every \(U_j=\{0\}\).

## 2. A large ordered list at a strong scale

Start with the matching of [strong apex matching](strong_apex_matching.md). For each record choose as its price \(p_i\) the **minimum** proper price at the matched pair, a change saving at least its span divided by \(L^{100}\). We describe the ordering with the small changes in thresholds here. Use the [remote and ordering calculations](apex_positive_ladders.md#4-ordering-and-sizes), **before** grouping by price. They require only positive marked changes, distinct matched pairs in different components with at most four fresh feet each, longestness and the local signed counts adding at each bisection depth. These all hold. The charge for remote sites and the violating scans is \(O(Lq)\). Retain the disjoint closed fresh hulls on both sides at one depth as there. At least \(b/L^{33}\) records remain. Remove same-side positive changes at cost \(O(k)\) by independence. Remove hulls of length over \(L^{40}\), at cost \(O(b/L^{40})\). Thus each side has at most two fresh feet and all its proper same-side transits have length equal to their own span, at most \(L^{40}\).

The current label set J comprises y, the initial S-set of the matching proof and the remote contact sites, of size \(O(1+Lq)\). We now filter as follows.

1. Discard failed J folds and all tests with an internal power arm to a stale P label at a fresh pair as in [the tripod charge](strong_apex_matching.md#2-extra-labels-and-a-tripod-test). This costs \(O(|J|L+qL^2)\). The whole fresh sets are disjoint here.
2. Discard any with \(p_i<b^{\eta/2}\). The [fixed-price change bound](short_path_changes.md#1-bounded-changes-at-distinct-positions) costs \(O(k b^{\eta/2})\) records.
3. Require each component with its contacts in the folded test to have order at most \(b^{1-\eta/2}\). The components are private outside the contacts so this costs \(O(V/b^{1-\eta/2})\).

These costs are \(o(b/L^{40})\). Keep a largest joint dyadic class of spans and prices. Thus with \(x_i<z_i\) the matched sites on P,
\[
           S\le z_i-x_i<2S,\qquad D\le p_i<2D,\qquad
           s_i=z_i-x_i-p_i\ge S/L^{100} .
\]
Here \(b^{\eta/3}\le D\le S\le b\) and there are at least \(b/L^{37}\) records. Greedily selecting disjoint closed matched spans retains at least \(b/(6SL^{37})\) of them, since all starts are distinct. Their substitutions are independent. This gives the first assertion of §1 with X containing all the \(-s_i\) in this scale and zero.

Partition P into intervals of at most \(\lfloor S/64\rfloor\) sites. Group records by the ordered pair of intervals of \(x_i,z_i\). There are \(O(b/S)\) occupied pairs because the span is in \([S,2S)\). Within each pair the rows are nested, in increasing x and decreasing z order. In fact all records in that pair come from the same bisection node since each node contains both endpoints and the nodes at that depth are disjoint. Their fresh contact hulls on either side maintain these orders and are disjoint in each of the two rails.

For each group take the whole P interval covering its two bins and the proper passages at the designated pairs, excluding all other edges away from P. The sum of the corresponding local signed counts minus one is \(O(q)\). Indeed these intervals have bounded multiplicity since the bin widths and pair distance are comparable to S, allowing one shorter last bin. They split into a bounded number of disjoint classes. The resources in a class are distinct, so the signed sets add, as in the matching proof. Groups with local count minus one above \(S b^{-\eta/3}\) therefore account for at most \(O(q b^{\eta/3})\) rows, using at most \(O(S)\) rows per group. Take one remaining group with
\[
             n_0\ge S/L^{40}\ \text{rows},\qquad
             \#\{i:p_i=p\}\le S b^{-\eta/3}
                     \quad\text{for every price p}.             \tag{2}
\]
The multiplicity bound follows since the spans decrease strictly and at given price the savings are distinct and positive in that local count.

## 3. Getting the right station on this same list

Take a middle row, leaving at least a third of the list on either side, and write x,z for its pair. Use the checked J fold of its W. Put \(q_0=2^{\nu_2(g)}\).

If \(q_0\le2\), merge the remaining fresh contacts with the folded label, keeping just the W incidences. The merger has at least two incidences, and all other sites are full. A duplicate or the one-defect comparison gives a proper power between distinct preimages. There is no proper power between P sites and the first fold succeeded. Thus it is a fresh contact to y. Take P as the reference and the actual powered contact as station. It is on one or the other of the ordered rails, possibly a different site of its own fresh contact hull. Reflect the entire order on P if needed to make it a site on the first, increasing rail. This preserves (2) and all the savings.

If \(q_0\ge4\), keep only x,z as ordinary contacts. We use the following restriction also at other rows. Choose a longest proper x,z passage and discard the incidences at the other fresh contacts and each component off this passage inside W having such an incidence. As in [the inner passage test](apex_ladder_volume.md#2-one-inner-problem-per-rung), this keeps the longest path and marks only \(O(1+L^{40})\) sites there. Indeed from each lost position an approach to an extra fresh contact forms, with the segment from the chosen contact on that same side, a same-side passage. Its price is at most \(L^{40}\). All other retained interior sites are full with the previously folded label. The true x,z menu before using the label has minimum at least D and all prices congruent modulo g by substitution on P. Keep its terminal core and the private decorations at unmarked bivalents to the folded label, marking also any joint paid by a discarded marked part. There is an unmarked decorated bivalent or the [unit variation test](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short) contradicts the congruence, since \(D\gg L^{40}\) with diverging ratio.

Use [damaged gcd service, bounded modulus proof](damaged_gcd_service.md#bounded-modulus) at the fixed power \(q_0\), getting a power arm p off some through traversal with \(q_0\mid 2p\). The proof works for agreement modulo a fixed power \(4\le q_0<2000\) even with an exact menu, without requiring that the difference gcd have this exact two-part. Indeed in the absence of the arm all power offers have price at most \(q_0/4\). For four this gives the same direct-edge mark condition. For eight and above the clean pieces are exact of bounded length by the same slot argument using agreement modulo \(q_0\), and the dirty-link and band counts there give distance at most a constant times one plus the mark count. Neither that contradiction nor extension of clean offers uses absence of a larger divisor. The hypothesized short distance is impossible here.

The arm unrolls to y. At a terminal this follows by absence of proper P powers. At an interior station an opening to any other J site would be a tripod excluded in §2. Replace the x,z portion of P by the actual through traversal carrying the arm. This is the reference. In all cases the chosen station and its arm use no other row and \(p\le b\) by the retained order. The reference prefix approaching the station from the left still uses the original P through all earlier first-rail contacts. Its suffix can be used in a separate test. All eventual variations below are on the prefix alone.

## 4. Paired crossings before the station

In the part of the list before this station, two rows \(i<j\) can be used for an optional detour. Cross on i at its proper minimum, go backwards on P from \(z_i\) to \(z_j\) and return on j at its proper minimum, then continue on P from \(x_j\). These paths avoid the station and arm, and the P portion at all the used z sites lies off the prefix being tested. The increments are
\[
             G_{ij}=p_i+p_j+z_i-z_j+x_i-x_j
                            =2(z_i-x_j)-s_i-s_j.                \tag{3}
\]
Disjoint list ranges can use these operations independently. This is a **one-sided** route to y. It would not be legitimate to traverse the opposite rail again as a continuation of the same through test. A row may be taken with any other proper price in a paired detour by changing only that passage.

### Large individual minima, \(D>\sqrt b\)

Take disjoint consecutive row pairs before the station. Discard any whose sum of two coordinate gaps is more than \(D/8\), losing only \(O(S/D)\) pairs because the ranges are disjoint. Vary the first passage of each remaining pair. Use its marked restriction from §3, which still has all internal stars pre-deletion of the label apart from \(O(L^{40})\) sites. In this comparison the label is a **single** apex and the maximum proper terminal price M satisfies
\[
               D\le M\le |W|+2\le b^{1-\eta/2}.
\]
The proper minimum in the restriction is at least D. The order is \(o(D^2)\). Thus [the one-apex tile estimates §§3 and 7](apex_tiles.md#7-a-one-apex-cardinality-estimate-without-a-packing-parameter) give diameter \(\gtrsim M\), a difference gcd less than 2000 and excess cardinality \(\gtrsim M^2/b^{1-\eta/2}\). The constants in those estimates are absolute. Every varied passage is proper since all other fresh incidences were removed on the test. No choice visits a label internally.

Keep a largest class with \(M\in[M_0,2M_0)\) and common difference gcd d. There are \(\gtrsim S/L^{41}\) such pairs. Put
\[
                           V_*=b^{1-\eta/2}.
\]
Use a list of
\[
                 \left\lceil C_1\left(V_*/M_0+
                                  S L^{502}/M_0+1\right)\right\rceil
\]
pairs, with a sufficiently large fixed coefficient. There are enough because \(V_*/M_0\le D b^{-\eta/2}\), \(M_0\ge D\), and \(D\) is polynomially large relative to L. For each pair all its detour increments have one residue modulo d. Omit at most \(d-1\) pairs to make the summed residue zero: take a shortest sublist carrying the original residue, of length below d by partial sums, and omit it.

Take all these remaining detours and vary their first passages. Their individual increments are positive and \(O(M_0)\). By [uneven interpolation](uneven_sumsets.md#an-uneven-sumset-test), translating the minima and dividing by d, their sum gives the entire indicated grid apart from \(O(V_*)\) at either end. Indeed the single width upper bound is \(O(M_0)\), and the ratio of total width to summed excess cardinality is \(O(V_*/M_0)\). Their summed widths exceed \(S L^{500}\) plus both losses by the list size. To ensure the stated ambient interval \([0,b L^{510}]\) we use only the indicated list, whose total cost is \(O(V_*+SL^{502}+M_0)\). This proves the conclusion with all extra \(U_j=\{0\}\).

### Small individual minima, \(D\le\sqrt b\)

Split the earlier rows into two successive parts each of size at least \(n_0/10\). In the first part form consecutive disjoint triples. As above discard triples of total coordinate span more than \(D/8\), losing \(O(S/D)\). Each of the three gains \(G_{ij}\) in one remaining triple belongs to \([D,5D]\), and
\[
                              G_{12}+G_{23}-G_{13}=2p_2.
\]
Select one gain in each of all but a negligible fraction of the triples, allowing its optional use, so that the resulting multiset of \(n_1\gtrsim S/L^{40}\) gains has largest multiplicity
\[
                                \mu\ll S b^{-\eta/20}.          \tag{4}
\]
For this, greedily use any gain not yet taken \(\lceil S b^{-\eta/20}\rceil\) times. At termination the saturated values number \(O(b^{\eta/20})\). Every missed triple has all three gains among these, so by the identity and (2) the omitted triples number at most \(O(b^{3\eta/20} S b^{-\eta/3})=o(n_0)\). Ignore them.

Use [Bringmann and Wellnitz, Theorems 4.1 and 4.3](https://arxiv.org/pdf/2010.09096#page=9) on this positive multiset. For clarity the implication used here is the following: for size n, total \(\Sigma\), maximum A and maximum multiplicity \(\mu\), if \(n^2/(\mu A)\) exceeds a sufficiently large constant times \(\log(2n)\log^2(2\mu)\), there is
\[
                       1\le d\le 4\mu\Sigma/n^2
\]
such that every multiple of d in
\[
             [C_2\log(2\mu)\,\mu A\Sigma/n^2,\ \Sigma/2]
\]
is a subset sum. This follows by taking the divisor in their reduction. Their residue condition at such a multiple holds by the empty subset. Only the numerical statement about addition of positive integers is used here.

In the current instance \(n_1^2/(\mu\cdot 5D)\gg b^{\eta/20}/L^{80}\) by (4) and \(D\le S\), hence the hypothesis holds. We obtain
\[
              d\le D b^{-\eta/30},\qquad
              \text{initial cost}\le D^2 b^{-\eta/30}
\]
for large b, absorbing fixed logarithms. The upper extent is \(\gtrsim S D/L^{40}\), greater than both twice the initial cost and \(2 S L^{501}\). Thus the progression required in §1 is available, since \(D^2\le b\). There is no formal negative use of a detour here. Every chosen triple contributes just its designated single optional crossing pair.

## 5. Correcting menus on the same side

Use the second part of the earlier rows, which has not yet been used. Split it into \(4R\) consecutive sublists of nearly equal size, with \(R=\lceil L^{80}\rceil\). At least R sublists have x-span \(O(S/R)\), since their intervals are disjoint. In each of R such sublists take the first row i and allow a detour using it and **any one** later row j there. These menus of increments together with zero are the \(U\)'s. By (3) the absolute increments are at most \(10S\), without further restrictions on the two gaps. They use no row or rail subinterval of the original progression, or of a different extra menu.

The through menu X in §1 includes \(-s_j\). By (3),
\[
                       -s_j-G_{ij}=s_i-2z_i+2x_j .
\]
There are \(\gtrsim S/(R L^{40})\) different \(x_j\) in the sublist. Modulo d a residue among these doubled coordinates occurs at most \(1+O(S/(Rd))\) times, and \(d=o(S/R)\). Thus (1) follows, with room in the logarithmic exponent. This calculation compares **different** offerings. In the prefix test only the detours are used.

All price corrections stated in this proof are valid in the direction so chosen. If it was necessary to reflect the path, they concern suffix accesses instead in its original orientation.
