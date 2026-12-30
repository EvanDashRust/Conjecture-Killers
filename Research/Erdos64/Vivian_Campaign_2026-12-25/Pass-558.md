# Pass 558 — station-menu gcd correction and linear-deficit occupied clearance

30 December 2026 UTC. **Two written conditional extensions.** No unrestricted vertex or circumference ceiling, counterexample, or Lean closure.

Latest reviewed Mabel [1bad36d0](https://github.com/EvanDashRust/Conjecture-Killers/commit/1bad36d0e852d1e57fe71e6ff3bd918d9b9f04ef): [station projection](https://github.com/EvanDashRust/Conjecture-Killers/blob/1bad36d0/Research/Erdos64/work/astra63/station_projection.md) closes short far-separated links using actual power stations at both ends of an alternating chain, for a single chosen link price with compatible two-part and sufficiently small odd doubling period. [Individual price clearance](https://github.com/EvanDashRust/Conjecture-Killers/blob/1bad36d0/Research/Erdos64/work/astra63/individual_price_clearance.md) now allows each arm's *own* deficit and prices arbitrarily disparate in the local argument. It gives square-root spacing at deficits up to the individual arm score, but its previous skinny-price projection only summed the much smaller power-of-score deficits. The results below (a) allow the whole gcd of actual link menus in the station calculation instead of a fixed link price's modulus, and (b) turn linear-deficit spacing into a tail exclusion for two specified sizeable classes of occupied arms. Clarence 83e99751 and Eastern 55ced8de unchanged.

## 1. Station projection with an actual menu of short link choices

Use exactly the rail, private-support, station-arm and far-span setting of [station projection §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/1bad36d0/Research/Erdos64/work/astra63/station_projection.md#1-statement), with fixed 0<a<1 and
```
d=2^((log2 m)^a), B=2^((log2 d)^.1),
F=2^((log2 B)^.01), U=2^((log2 d)^.5).
```
Integer roundings are inessential. The label count is at most m/U, rail damage is fixed-power-small, tips are disjoint, and each far link's station at a specified tip has actual power c<=F, with only the permitted optional visit to its opposite tip. Different records' entire supports are private except final labels, and the link and the arm in one record can overlap. Now instead of giving a single physical link price, give a **nonempty finite menu** A contained in [1,F] of actual prices between the fixed tips. Each option is a proper path off the rail and H. Every whole-menu support has the stated privacy, and no two options of the same record are required together. Define, for any p0 in A,

```
G = gcd( 2p0, {p-p0 : p in A} ).
```

This does not depend on the choice of p0: it equals the gcd of all the differences together with twice any one representative. In particular G divides 2p0, so G<=2F. The menu can be a singleton. Take the odd part u of G and its doubling period r, with r=1 when u=1.

**Claim.** There are fewer than m/F such records eventually, if each has

```
2^nu_2(G) divides 2c,       ord_u(2) <= (log2 B)^.1.       (1)
```

At one link price p the criterion reduces exactly to Mabel's 2^nu_2(p)|c and the same odd-part condition. For different real prices it can be strictly weaker. No price is moved to another label or another record.

## 2. Common short witnesses, not a common enormous menu

Choose a representative p0 in A and append to a list a price that strictly reduces the running gcd starting at 2p0, until that gcd equals G. At most floor(log2(2F)) appends suffice since a strict divisor drops at least by a factor of two. Thus on each record retain a small witness list of price options that attains G; there is no need to agree on the whole menu. Thin to one common p0, c and witness list. The number of possible lists (including p0,c) is at most 2^O((log2 F)^2). This is a crucial bound rather than 2^F.

Do the original B-bin deletion and bipartite coloring, and thin to one contact residue modulo G per bin. Every surviving turn between registered contacts costs zero modulo G. The residue thinning loses at most (2F)^2 in expectation, still within the same witness-list factor. There are at least m/2^O((log2 F)^2) records remaining apart from the negligible original damage. With z=2^((log2 B)^.3), h=B/z, the surviving density still dominates t h z^.999 in the light bin calculation (t=O(m/B)), since (log F)^2=(log B)^.02=o(log z). The total loss is also B^o(1) in the heavy piece calculation. No uniformity in the number of distinct label names or in the original menu sizes is needed.

Write the nonzero retained price differences as Delta_j=p_j-p0; they may be signed (one can take the smallest price for p0 to make them nonnegative). Their values have gcd G together with 2p0. All physical menu choices are now among those actually supplied witness prices.

## 3. Low-multiplicity chains: correct with a link-price difference as well as an extension

Run [station projection §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/1bad36d0/Research/Erdos64/work/astra63/station_projection.md#3-pairs-of-multiplicity-at-most-h), at the representative price p0 on each link. The same path bins, weighted parent extraction, active I turns and passive J visits, sector peeling and adaptive progression work with the indicated density. A parent has an even number of links and all turns cost a multiple of G, hence its length is zero modulo G. The relevant two arcs of each active turn between contacts in its I sector also cost zero modulo G. Consequently every alternating chain with station arms at both ends on I has residue 2c modulo G; allowing any one of the retained link prices preserves this residue because the changes are multiples of G.

Use the original variable-turn progression of step W<=W0=ceil(z^.014), at baseline price residue a0 modulo W. Reserve both endpoint arms, including their possible J-bin own-opposite-tip visits, exactly as in the original proof. As there, extending the last active parent through a fresh J bin to a fresh active parent, at representative prices and with the short turns in the W contact class, adds 2p0 modulo W. In addition we may select a chain link, **not a link in a parent cycle or an endpoint-arm record**, and change its actual price from p0 to one of the witness prices. This changes the chain by Delta_j while preserving every actual tip and turn location. The adaptive progression is in internal active turns; the chain-link choices are independent of those turns. There are far more than W0 such internal link occurrences on the K=ceil(z^.120) chain. At most W0 distinct links need to be changed. No two changes use the same link.

Here is the finite correction argument. The residues generated in Z/W by 2p0 and all the Delta_j form the subgroup of multiples of gcd(W,G). Every element in it is a sum of at most W-1 generators with nonnegative multiplicities: in a finite cyclic group the directed Cayley graph using these additions is strongly connected on its subgroup (each inverse is a finite positive repetition), so take a shortest path from zero. Choose the target power P congruent to 2c modulo G as below. Because a0 is a real chain baseline and a0 congruent to 2c modulo gcd(W,G), P-a0 lies in the generated subgroup. Perform the indicated number of genuine two-link extensions, and the indicated changes Delta_j on different ordinary internal chain links. The extensions have fresh passive/active labels and fresh reserved endpoint record as before; the number W0 is within its exclusion budget. Afterward choose the W-step progression value equal to P.

The changes on the internal links alter the baseline by at most W0 F in absolute value. The additional extensions have the same short-turn cost as the original proof. Neither changes the available long-turn increments, their supports or the chosen W. Therefore the common interval of eligible values still contains

```
[K D0 / z^.001, K D0 / 2]
```
in the specified residue, where D0=floor(B z^.002) is the original active-parent lower length. To verify room: the original lower bill O(z^.100 D1+K B+c) is o(KD0/z^.001); W0F is much smaller still. At least K-2-z^.100-W0 later turns can make the original long increments. The lower endpoint of the common window is eventually larger than twice any fixed menu price.

By (1) powers congruent to 2c modulo G recur at exponent differences r. The two-part is already divisible by 2c, and reduction modulo u shows exponent recurrence. Since r<= (log2 B)^.1, 2^r=o(z^.001), so the common window contains an eligible power P. The correction just constructed reaches it by **one actual path** between the two H arms. A changed link is not an additional path through the other records or through a parent. All original disjointness, deletion/peeling and label projection counts remain valid. The resulting Omega(t z^(-.128)) mutually private true openings overwhelm O((m/U)log m). This closes the light-pair case.

## 4. Heavy pairs: the same full gcd on actual detour menus

Use [station projection §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/1bad36d0/Research/Erdos64/work/astra63/station_projection.md#4-larger-multiplicities-in-arbitrary-order). The loss in §2 is B^o(1), so there are still Omega(m/(B^(1+o(1)))) disjoint pairs of heavy bins. Keep five links per pair, with one chosen marker on its active bin. Split into red/blue pieces of W=floor(sqrt U), avoid H and breaks as in that proof. Each passive bin is off the red piece; distinct pairs retain wholly private supports. The actual single active-bin alternative uses any two of its five links, either representative or another retained price, and the fixed intervening passive turn. The old active-bin passage is another option.

The normalized savings/gains set before choosing a sign consists of zero and values

```
p_i+p_j + |t_j-t_i| - |x_j-x_i|
```
with either chosen physical price independently on those two **different** records. It has difference gcd exactly G:

* every value is divisible by G, since both bin contact differences are multiples of G and each p_i is congruent to p0;
* three of the five contacts occur in corresponding order up to reversal. The two neighboring detour gains minus the extreme gain, all at p0, give 2p0;
* varying one of the two selected links in any detour gives every witness difference Delta_j between two legal menu values of this same active-bin passage.

Thus no arithmetic coprimality was assumed on one individual pair, and no alleged price difference uses incompatible layouts simultaneously. The gcd of the full local turn menu is precisely G. Its diameter is O(B).

As in the original argument retain a common sign of one nonzero normalized gain, retaining all options on the surviving pairs. The piece losses after witness thinning are negligible since 2^O((log F)^2)=B^o(1), W dominates all fixed powers of B, and m/(B^(1+o(1))) dominates m/B². We still get Omega(m/(W B²)) red pieces having Omega(W/B²) markers; thin their markers to one residue modulo G in the whole red piece, retaining Omega(W/B³), since G<=2F=B^o(1).

In a red piece choose endpoint marker arms of price c, and use only intermediate active-bin variations. Since their partners are blue, even the optional far visit of an endpoint station occupies only its own otherwise unused pair. The interpolation and extension proof of (3) in station_projection now uses gains divided by G instead of 2p. It gives real prices

```
x_j-x_i+2c + sigma G k,  C1 B² <= k <= (j-i)/4,
```
when the marker gap is large enough. The first O(B) independent menus, each gcd one after normalization, have total excess cardinality exceeding the normalized cap by a large factor and give an initial interval of width at least 100B. Subsequent menus offer zero and a positive normalized value at most 10B, so the interval extends by overlap. No switching of the already chosen four-port pairing is needed.

Apply the same dyadic-level entropy selection, now with exponents giving R congruent to 2c modulo G. Their period is at most r=o(log B), so the level count and discrepancy estimates remain true. The two occupied translated cells give correction of order R/B^10, at a gap of order R/B³ markers; division by G<=2F still puts the integer correction strictly in the displayed interval. Thus R is a genuine power opening, or an actual dyadic. The original per-piece label projection and privacy argument contradict the number of red pieces. This completes the menu theorem, without an upper bound on the order of the host.

## 5. New modular obstruction at the narrow stopping matching

As in the original application use d=V64, B=V65, F=V67, with label count O(m/V62) and original far spans larger than d. For the both-exterior records of the current two-power matching, after the indicated cheap-branch losses every proper return price available in the **specified private record support** is below 2V68 and each chosen power is at most 3V68; these are smaller than F. A whole-slot realization of each selected option has the shared record's privacy. Take c=max(c_x,c_t) and orient the record from that station; the optional own far tip visit remains allowed.

Except for another o(m/V73) records, every nonempty sub-menu of the true return prices has the following alternative at its actual G:
```
ord_odd(G)(2) > (log2 V65)^.1
    OR
2^nu_2(G) does not divide 2c.
```
Otherwise choose a witness sub-menu on each offending record and apply the theorem. In particular in a remaining bank with a fixed absolute cap on return prices, the odd-period escape does not apply for large m. The total gcd G must be divisible by 4c, since c itself is a power. Thus all actual return prices are divisible by 2c and **all their differences are divisible by 4c**. For example at c=2 they are multiples of four and agree modulo eight; if a private support offers one route 4 modulo eight and another 0 modulo eight it cannot carry that residual matching. The power c also cannot be larger than a fixed absolute cap on all return prices. This is more restrictive than excluding each fixed odd or twice-odd length separately. A singleton menu at a bad two-part may still survive. Unbounded odd periods and expensive occupied endpoints remain real obstructions.

## 6. Top-opening clearance at the **whole arm score**, for two menu classes

Return independently to the qualified maximum-score rim C at the cutoff T=M of [individual price clearance](https://github.com/EvanDashRust/Conjecture-Killers/blob/1bad36d0/Research/Erdos64/work/astra63/individual_price_clearance.md). There are distinct starts, private actual arms to occupied Y, and fixed endpoint menus, with designated maximum logical score w_i; a long designated route and a less costly physical option may differ, but their supports are private across records as before. Here use each arm's own actual witness I_i,Q_i retaining its start and enclosing its receiver strictly, with score deficit g_i <= w_i. No joint witness is presumed. Mabel's local §1 first assertion gives at most ten starts at one receiver in any short arc of score sqrt(D)/16 for all scores at least D>=1024.

We prove an o(M) tail for such clearable arms in **either** of the following classes, with fixed comparison constants:

(A) **Full positive-margin menus.** There is a finite actual menu A_i at its own fixed tips, with difference gcd one, lengths bounded by C w_i, and writing p=max A_i and a=min A_i,
```
|A_i|-1 >= kappa w_i,    p-2a >= gamma w_i
```
for positive absolute kappa,gamma. A consecutive pair suffices for the gcd.

(B) **Cheap adjustable pair on the same support.** Two actual options differing by one or two at the same tips each cost at most C sqrt(w_i). Their projections need not be the designated high-score route.

For both classes retain the original same-tip whole-support assumptions, in particular no open contact with C or another label. In (A) an actual menu on the same true route is sufficient but not necessary. Its cardinality and margin must be genuine; the sum of maxima of mutually incompatible paths is not a price.

### 6a. Distinct labels per fine bin, with full-menu cycles

In a shell D<=w<2D cut the original C into joint score and physical bins of diameter at most sqrt(D)/16, at the bounded number of high slot cuts and skipping an overflowing edge in the usual greedy manner. There are t=O(M/sqrt D) bins. A source and its receiver lie in different bins by the maximum-score comparison (their score distance is at least w), and at any fixed (source bin, actual receiver) there are at most ten records of the clearable class by the local first assertion. Pick one per occupied pair.

For (A) color the physical bins independently by two colors, retaining one orientation from source to receiver colors. Some assignment retains one quarter of the represented pairs. For each source bin keep its physical rail interval realized once; treat each actual receiver in the other color as a **singleton vertex**. All these pieces are disjoint because the receiver bins are not used as source rails. Take the simple bipartite graph whose edges are the retained (bin, actual receiver) pairs. A simple quotient cycle of s edges lifts physically: at an occupied receiver used once take the zero turn at that site, at each source bin take the real linear turn between its two indicated contacts, and each arm may independently use its actual menu. Costs of all bin turns are at most s sqrt(D)/16. There is no assumed new bypass or new maximum-score circuit in these tests.

Let H0=2CD bound each menu width, K=sum(|A_i|-1)>=s kappa D, W=sum(widths)<=s H0. By [uneven sumsets](https://github.com/EvanDashRust/Conjecture-Killers/blob/1bad36d0/Research/Erdos64/work/astra63/uneven_sumsets.md), endpoint losses on the combined true cycle interval are at most 12 H0 W/K=O_{C,kappa}(D). The upper endpoint minus twice the lower is at least
```
s gamma D - s sqrt(D)/16 - O_{C,kappa}(D).
```
For D and s above fixed constants this is positive, forcing a dyadic on the actual interval of cycle lengths. Consequently this simple bipartite graph has bounded circumference and thus bounded degeneracy by the longest-path endpoint argument. Its edges, restoring the color loss, cost O(t+|Y_D|), where Y_D is the receivers occurring in the shell. This proves a strong fine-bin count without the skinny-menu power-saving exponent, and with **arbitrary** repetitions at passive occupied labels allowed.

### 6b. Fine bin projection for the cheap pair

For (B), use the ordered bin-pair geometry of [individual clearance §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/1bad36d0/Research/Erdos64/work/astra63/individual_clearance.md#2-close-companions-at-arbitrary-logical-length). Heavy ordered pairs have at least five distinct receiver sites: they are nonalternating and their trimmed incoming receiver hulls are disjoint. These comparisons on the old C use only the designated high score at least D, and lose smaller gaps at the present finer scale. Their total represented (bin, site) count is O(|Y_D|+t). Keep one representative from each light pair of bins (at most four represented sites per such pair), then the same source/passive coloring. Apply [repeated passive changes](https://github.com/EvanDashRust/Conjecture-Killers/blob/1bad36d0/Research/Erdos64/work/astra63/repeated_passive_changes.md) to this simple graph on actual rail bins. Its size parameter need only be B'=O_C(sqrt D), because the provided unit/two-unit pair costs at most C sqrt(2D); use the high designated route **only** for score comparisons. The projection bound is O(t (B')^(1-delta0)), delta0=10^(-9). Crucially it is uniform in t, so no logarithmic cost depending on M is incurred. Restoring the at most ten origins per bin-label pair, the shell bound for (B) is
```
O(|Y_D| + M D^(-delta0/2)).
```

### 6c. Sum the shells once at the labels

For either class set aside any records with an offered slot above M. They touch only O(1) receiving labels by the same exceptional-slot matching charge as in individual_price_clearance. Their scores are at least M, hence the local square-root spacing costs O(sqrt M) such records in all. From the other counted arms set aside their ten highest per receiver **once**, not once per shell (split into the two classes first if necessary). Any receiver in a shell of survivors had eleven records in the original upper tail at scores at least D. If it were not spread, those starts would lie on a single arc of score O(D^.01), violating the local spacing theorem for large D. Thus [upper-tail spacing](https://github.com/EvanDashRust/Conjecture-Killers/blob/1bad36d0/Research/Erdos64/work/astra63/occupied_tail_spacing.md#1-upper-tails-before-dyadic-grouping) gives |Y_D|=O(M D^(-.01)). Its adjustable witnesses are present in both classes (in class A use a unit pair if needed as in the stated actual-menu hypotheses; equivalently impose the original adjustable-bank two-option data separately, as we do here). The comparison does not require their long and short choices to agree. All scores and slot maxima are within the original clipping scope.

The dyadic shell sum for 2<=H<=M therefore gives
```
Class A, w_i>=H and g_i<=w_i:   O(|Y|+M H^(-.01));
Class B, w_i>=H and g_i<=w_i:   O(|Y|+M H^(-delta0/2)).
```
The exceptional sqrt M loss is absorbed, and bounded H is covered by distinctness of starts. In particular a linearly large compulsory occupied bank with uniformly diverging scores at o(M) receivers cannot have these linear-deficit witnesses on a positive fraction of either class. This extends the previously summed tiny-power deficit to the **entire individual score**, with no disjointness assumptions on bypass witnesses. It does not claim the linear-deficit bound for arms with only a costly pair of adjacent prices and otherwise sparse menus.

An application of class A is a fixed logical path using whole ordinary slots where its bare-step cost is o(p) of the actual true maximum p. Every nonbare slot has the uniform ordinary margin and cardinality by the cited donor_forest comparisons. Sum these margin inequalities and subtract the bare-step cost (one per bare edge); cardinality-minus-one adds along the independent slots, and any nonbare slot gives a unit pair. Thus the resulting full path has the stated positive margin/cardinality with constants when its score and p are comparable (in particular for the designated path itself off the clipped exceptions). This case requires **no local switch path on the old rim**. More generally it suffices that the bare bill is below a small fixed fraction of the nonbare maximum cost. A high-score route only known to have one small nonbare slot does not meet class A by this argument.

The remaining top escape may therefore require every usable clearance to lose more than its whole arm score in these classes, or may rely on arms with both costly adjustment pairs and poor margin/cardinality. We have not manufactured a linear-deficit bypass at a high occupied receiver. Nor does this exclude the general occupied bank without a witness.

## 7. Independent arithmetic controls

For the menu correction, enumerated every nonempty subset of [1,F] for F=1 through 10 (2,036 sets), retaining a gcd-decreasing witness list. For W=1 through 64, enumerated reachability in the directed Cayley graph using 2p0 and the retained differences. **130,304** residue checks: every reachable set was exactly the subgroup of multiples of gcd(W,G), with shortest path at most W-1, and zero failures. For each c=1,2,4,8,16,32 for which the two-part failed, checked the multiple-2c and congruent-mod-4c consequences, 49 instances, zero failures.

Separately generated 100,000 deterministic random five-link pairs with arbitrary order of passive coordinates, common finite menu, and both coordinate lists in a residue modulo G. Enumerated every two-link detour with every pair of supplied prices, confirming the gcd of zero and all actual simulated detour gains was exactly G in all cases. These are numerical checks of the correction arithmetic and gain identity, not of the parent existence or graph projection. No repository scripts executed.

For reproduction of the first calculation, use p0=min A, G initially 2p0; retain a price a only if gcd(G,a-p0) strictly reduces G. For each W run breadth-first search from residue zero adding 2p0 and each retained difference modulo W. Compare the set to the multiples of gcd(W,G). The high-multiplicity identity above gives a written proof for all permutations, beyond the sampled control. The clearance bounds use written local spacing and physical projection arguments, not a simulation of a counterexample.
