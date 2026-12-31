# Pass 632 — exponential degree at the silent receiver, and a descending bank of weak raw bodies

31 December 2026 UTC. **Unrestricted problem OPEN.** Uses [Pass 631](Pass-631.md) and Mabel's major new [bare bipartite receiver core](https://github.com/EvanDashRust/Conjecture-Killers/blob/c9a39dc9075957651a531ebafb959e5dca581ba0/Research/Erdos64/work/astra63/receiver_bipartite_core.md), [silent receiver volume](https://github.com/EvanDashRust/Conjecture-Killers/blob/c9a39dc9075957651a531ebafb959e5dca581ba0/Research/Erdos64/work/astra63/silent_receiver_volume.md), [arbitrary matching exclusion](https://github.com/EvanDashRust/Conjecture-Killers/blob/c9a39dc9075957651a531ebafb959e5dca581ba0/Research/Erdos64/work/astra63/all_matching_bands.md), and [extremal prefix reduction](https://github.com/EvanDashRust/Conjecture-Killers/blob/c9a39dc9075957651a531ebafb959e5dca581ba0/Research/Erdos64/work/astra63/extremal_sparse_root.md). The new deductions concern the single-dense-receiver branch of the comparable-scale sparse-prefix problem. We turn the local volume lower bound into a global scarcity-dependent **degree** bound, eliminate the entire low-incidence one-foot branch at sublinear prices, and turn marked-slot loss into a bank of smaller actual raw interval failures.

## 1. Setting and global claims

In Mabel's convention H is the original raw's prefix cutoff; H/2 is the ordinary two-track cutoff. Let \(K_\sigma\) count actual raw terminal prices of the specified parity \(\sigma\) through H. Thus \(K_\sigma=o(H)\). Do not confuse this with the campaign's circuit minimum-price scale K.

Take the dense fixed receiver y list after the thinning in receiver_bipartite_core and silent_receiver_volume. Let m be its number of distinct private W's, \(m=\Omega(H)\), x_i their distinct assigned starts on one flank, and \(b_i\) the maximum proper price in W_i between **any** distinct actual exterior contacts. Use \(b_i=o(H)\), \(b_i\to\infty\) uniformly, and \(r_i=|C_i|=o(b_i)\) uniformly (in particular bounded r_i). All internal slots and all contact slots other than those to y are bare, and the bare core F_i=W_i+x_i has the actual common parity bits. The proper x_i,y menu is dense, with at least \(c_0 b_i\) choices, and k_i of these choices provide the prescribed terminal parity. Here \(k_i\ge1,\ k_i=o(b_i)\) as in Mabel's volume theorem. Let \(B_*=\min b_i\) on the list. Let D_y be the **logical degree** of the one actual receiver within the opening.

New conclusions, under these hypotheses:

* A positive fraction of the components have \(b_i/k_i\ge c m/K_\sigma\). The single receiver has
\[
             D_y\ \ge\ c' m B_* \exp(c' m/K_\sigma).               \tag{1}
\]
The counted neighbors are actual bases of **nonbare** y slots, not just sites in the bare exponential volume. In particular a polynomial degree bound in H would force \(K_\sigma=\Omega(H/\log H)\).
* If all the selected W's have just one surviving rail foot, then y is itself a cut label. The exponential projection bill of Pass 631 also applies, and the two exponential expenses multiply:
\[
       D_y\ \ge\ c m \exp(c_1 m/|Z|+c_2 m/K_\sigma).              \tag{2}
\]
There is no residual bounded-degree qualification for the low-incidence one-foot branch.
* Fix any sufficiently small positive relative margin \(\delta_0\) and any fixed large threshold J. At least
\[
                 c_{J,\delta_0}\,m B_* \exp(c m/K_\sigma)          \tag{3}
\]
different private y slots in the retained subbank contain ordinary raws of maximum q>J which fail the **proportional interval** test \(E(A)\ge\delta_0 q\). Their open interiors are disjoint; \(q=O(k_i)=o(b_i)\) uniformly in W_i. This is a descending bank of genuine smaller interval failures, not necessarily a bank of sparse-parity raws. With both hypotheses of (2), the extra factor \(\exp(c_1m/|Z|)\) replaces B_* if larger. For any prescribed fixed L>=4, the bank can be required to contain a comparably large packing of private cycles of lengths in a single bounded interval [L,A_L], with A_L provided by the effective band theorem, not computed here.

None of these degree or volume bounds is an absolute ceiling. The multiple-contact, unbounded-label and macroscopic-price branches remain, as does the price regime p/H unbounded.

## 2. A global count implies an exponential local ratio

For i define \(t_i=\pi(x_i)+\pi(y)+d\), the actual fixed prefix translation in the receiver core proof. These t_i are distinct integer values. Every prescribed-parity x_i,y price, translated by t_i, is an actual prescribed-parity root terminal price in \([1,H]\). It lies in the interval \(I_i=[t_i,t_i+b_i]\); the entire interval is affordable since the reference prefixes and exterior cost are bounded by the fractions stated in the receiver proof and \(b_i=o(H)\).

For any T>=1 consider the records with \(b_i/k_i\le T\). Greedily select disjoint closed intervals I_i in decreasing length, only among those records. The selected menus are disjoint sets of actual prices, so
\[
                    \sum_{\rm selected} b_i
                          \le T\sum_{\rm selected}k_i
                          \le T K_\sigma .
\]
The triple enlargements of the selected intervals cover all corresponding origins t_i, and each such enlargement contains at most \(3 b_i+1\le4 b_i\) integer positions. Distinctness of t_i gives
\[
                    \#\{i:b_i/k_i\le T\}\le4T K_\sigma.          \tag{4}
\]
No packing of the original arms is required here; menus are charged by their disjoint price windows, not traversed together. Put \(T=m/(16K_\sigma)\), which tends to infinity, since m>=cH. At least 3m/4 components have \(b_i/k_i>T\).

Mabel's silent_receiver_volume now gives
\[
                        |W_i|\ge c b_i\exp(c' b_i/k_i)
                                \ge c B_*\exp(c'T).
\]
We can charge this volume to **nonbare** y-slot bases. In W_i together with its actual exterior labels, delete only nonbare y slots and mark their bases and all exterior labels. All remaining edges are physically bare, and unmarked sites retain every original logical incidence in the 3-connected completed skeleton. The inherited three-neighbor condition for this genuine region is exactly the hypothesis of [embedded loss](https://github.com/EvanDashRust/Conjecture-Killers/blob/c9a39dc9075957651a531ebafb959e5dca581ba0/Research/Erdos64/work/astra63/embedded_loss.md), applied to the actual bare graph of order below N. Write U_i^* for the bases of deleted nonbare y slots. We obtain
\[
                        |W_i|\le C(1+r_i+|U_i^*|).
\]
Since \(r_i=o(b_i)\) and the preceding lower bound holds, \(|U_i^*|\ge c_1|W_i|\) eventually. All these bases are different, inside W_i; the original simple skeleton has just one slot from each such base to y. They are also different across W's. Summing yields (1). For every such slot, Mabel's prescribed-parity slot count gives its complete maximum p<=k_i/kappa. In particular this is not a degree lower bound based on charging multiple physical incidences of one slot.

Since \(b_i\ge k_i T\ge T\) on the retained subset, B_* in (1) can be replaced with \(\max(B_*,T)\). Rearranging (1) also gives the necessary bound
\[
                       K_\sigma\ge
                     c\,m/\log(2+D_y/m).                         \tag{5}
\]
In particular if \(K_\sigma=o(H/\log H)\), D_y grows faster than every fixed power of H. This is a statement on one receiver; a large overall graph without a comparably large degree at that site is no substitute.

## 3. Closing the low-incidence one-foot escape, and multiplying rates

Recall Pass 631's two-fold certificate. When W has exactly one surviving rail contact x, it gives either a genuine power path from one cut label to a different cut label through W possibly using the designated private x internally, or total physical incidence at **both** sides (rail and cut) is at most two. In the latter case there are exactly two distinct cut labels each of degree one into the region.

Suppose a linear bank of one-foot records has sublinear b and the latter low-incidence property. Its number of contacts is bounded. Mabel's whole_component_bill gives the dense receiver branch for a linear subfamily with sublinear b, since the many-label branch does not apply. The receiving y on the opposite flank must lie in Z (otherwise it would be a second surviving rail contact). Theorems receiver_bipartite_core and silent_receiver_volume apply on the retained bank. Already the nonbare-degree argument of §2, even just using the local volume lower bound, forces \(|U_i^*|\to\infty\) for every retained W, contradicting the total of two physical cut incidences. Alternatively Mabel's local silent-base conclusion forces Omega(b_i) bare edges to y. This argument imposes no upper bound on physical degree, unlike the spare-parity exclusion in Pass 631. Thus among a linear bank of sublinear-price one-foot W, all but o(H) must admit the private projection certificate. If the number of contacts itself tends to infinity this is immediate from the cut incidence condition in Pass 631. A macroscopic-price subbank retains the distinct quadratic-volume alternative, not this elimination.

In the single-receiver one-foot branch all W of a retained subfamily are projection eligible. Let \(s=|Z|\). By (1) of Pass 631, for \(B=2^{m/(8s)-2}\), at most m/4 eligible W have b_i<=B, eventually. Combine with (4) above, allowing an arbitrarily small additional loss for the preceding thinning. At least a fixed positive fraction satisfy both b_i>B and b_i/k_i>T (if necessary use m reduced by a constant factor before selecting thresholds). Each has \(|U_i^*|\ge c b_i\exp(c' b_i/k_i)\). Hence the same y pays
\[
             D_y\ge c m\,2^{c_1 m/s}\exp(c_2 m/K_\sigma),
\]
which proves (2). This is not an assertion that the two rates are independent probabilistically: the union bound is on records, and the two separate inequalities hold on their intersection. The actual chosen power passages never use y twice. The comparison to \(|Z|\) is a count of the actual labels rather than a degree-weighted boundary size.

## 4. Large silent receivers require a descending bank of weak slots and raws

First a general slot arithmetic lemma, with the actual block-chain convention of general_pole_geometry. Let the nonbare slot consist of t ordinary raw through menus \(A_j\), with minima e_j, maxima q_j, and t_0 ordinary leads/bridge edges, where \(0\le t_0\le t+1\). Its full price maximum is \(p=t_0+\sum q_j\). Zero-cost identifications are not counted as edges. Define \(E(A)=\max_{[a,b]\subseteq A}(b-2a)\), intervals of integers only. There is a fixed positive \(\gamma\) for the ordinary raw margin
\[
                         q_j-2e_j\ge1+\gamma q_j.
\]
Every raw offers a unit pair by the ordinary comparison. Fix \(\delta_0>0\) and \(J\ge\max(2,2/\delta_0)\). Suppose every raw with q_j>J offers an interval of excess at least \(\delta_0 q_j\). No interval excess condition is imposed on raws with q_j<=J. Put \(\alpha=\min(\gamma,\delta_0/2)\).

If there are at least J small raws, use a unit pair from J of them. Their sum has an interval of width J. Every other small raw has gap at most J, so adding its whole menu fills an interval with the two extremes given by its minimum and maximum. If there are fewer than J small raws instead choose a unit pair in each and sum the corresponding intervals. In both cases at most J reserved small terms have used an interval instead of their full span. Per term the loss in excess against \(q_j-2e_j\) is at most \(2J\) since its reserved upper/lower are a+1,a with a<=J. All large terms add independently their stipulated intervals. Minkowski sums of intervals are intervals. Adding the true bridge count subtracts t_0 from excess; allocating one unit per raw term covers it except at most one. The small-margin bound pays at least \(\gamma q_j\) after this unit; for a large term \(\delta_0 q_j-1\ge(\delta_0/2)q_j\). Therefore the actual slot admits
\[
                   E(A_{\rm slot})\ge
                       \alpha\sum_j q_j-2J^2-1
                       \ge (\alpha/2)(p-1)-2J^2-1 .              \tag{6}
\]
For the last inequality use \(p\le2\sum q_j+1\), since every q_j>=1. Take \(J'=\lceil16(J^2+1)/\alpha\rceil\). For p>J', (6) is at least \((\alpha/4)p\). This is a full interval of true costs. In particular, no unproven conversion of a progression into a contiguous interval is used, and this lemma does not require a single small raw to satisfy W or V.

Now in each W_i of §2, retain every slot except those of maximum p>J' failing the actual proportional interval condition \(E(A_{\rm slot})\ge(\alpha/4)p\). Mark their bases and all actual exterior labels. By the bare bipartite result, all removed slots are y slots, and all retained edges with larger maxima satisfy the fixed interval condition. Unmarked stars are complete in the genuine partial region. Apply [marked_slot_loss](https://github.com/EvanDashRust/Conjecture-Killers/blob/c9a39dc9075957651a531ebafb959e5dca581ba0/Research/Erdos64/work/astra63/marked_slot_loss.md) with J' and alpha/4. If U_i^bad is the deleted base set, it gives
\[
                       |W_i|\le B_{J',\alpha/4}
                                         (1+r_i+|U_i^{bad}|).
\]
Since the parameters are fixed and r_i=o(b_i), the exponential lower bound proves \(|U_i^{bad}|\ge c_{J,\delta_0}|W_i|\). By (6) each of these slots must contain a real raw with q_j>J and \(E(A_j)<\delta_0 q_j\). Since every nonbare y slot is useful, its entire price maximum p is at most k_i/kappa by Mabel. The selected raws have \(J<q_j\le p\le k_i/\kappa=o(b_i)\). Their open physical supports are private, even across the same y, with raw terminals excluded. They are actual smaller occurrences in the original derivation.

This proves (3) on summing. It also forces k_i to diverge uniformly on the surviving bank at any fixed bound: with bounded k_i, choose fixed J above k_i/kappa, and loss under marked_slot_loss would bound \(|W_i|/(1+r_i)\), a contradiction. More importantly, the weak interval obstructions necessarily recur at strictly smaller price scales. This is **not** a restatement of sparse parity for those smaller raws: the conclusion is specifically proportional interval failure, so a subsequent application of the extremal sparse-root machinery would first need a parity-prefix transfer.

## 5. An actual short-cycle bank at arbitrarily high fixed lower length

Fix L>=4. The algorithm of [effective_band_test](https://github.com/EvanDashRust/Conjecture-Killers/blob/c9a39dc9075957651a531ebafb959e5dca581ba0/Research/Erdos64/work/astra63/effective_band_test.md) supplies a finite A_L>=L, with no cutoff computed in this work. Choose the J of §4 even larger, for example J>=10 A_L^2. Every selected raw is ordinary 2-connected, physically below N<=N_3, with exactly two low sites and size at least q_j+1>J. Effective_band_test guarantees a family of vertex-disjoint cycles of lengths in [L,A_L] of cardinality at least \((|X|/A_L-3)/A_L\). Delete at most two cycles meeting the raw's two ports. At least one remains, indeed a fixed positive fraction of the raw order depending on A_L. Take these cycles in each selected raw. Since the open supports are mutually private, all are truly vertex-disjoint in the original raw (including when ports were identified with y or a base). We obtain a packing with at least the count in (3), with constant now depending on L. This does not say these cycles concatenate onto one physical cycle or are all in an arbitrary maximum unrestricted packing.

One can instead use the absolute chorded-cycle quota to get a uniform bounded-length chorded bank across **all** nonbare y slots, whether weak or not. For sufficiently large ordinary raw order n the packing covers >=n/C-2 sites by bounded chorded cycles; at most two cycles hit ports. For the remaining bounded-order raws, deleting their two bivalent ports leaves m=n-2>=3 interior sites and at least ceil((3m-4)/2)>=m internal edges, so there is a cycle avoiding both ports. The case n=4 would have a square because both nonports have degree three; smaller n impossible. Thus after increasing the absolute length bound to cover the bounded small orders, each raw supplies Omega(n) disjoint cycles off its ports (not necessarily chorded for the small ones). The raw orders on a slot sum to at least its maximum price up to a constant since bridges <=number of raws+1. This gives an independent absolute bounded-cycle packing of size at least a fixed multiple of the summed nonbare y-slot maxima, not just the degree. We use no presumed order cutoff for the minimum witness here.

## 6. Rate transfer from the long plain row

A quantitative bookkeeping observation connects (1) to the parent superlinear-price denial. Use the row of [plain_parity_images](https://github.com/EvanDashRust/Conjecture-Killers/blob/c9a39dc9075957651a531ebafb959e5dca581ba0/Research/Erdos64/work/astra63/plain_parity_images.md), with n_0=Theta(R) when applying the full half-branch result. Let Xi be its actual number of holes in the enlarged **primary image** set Z' of §3 of that note (not our opening's cut Z). Xi=o(n_0). Its interval proof yields quantitatively, for every lambda>0, at most \(C(\Xi+1)/\lambda\) plain sites with some \(t\le L_I/3\) at which the odd count is at least lambda*t. Indeed choose the forward or shifted-backward interval containing the image origin in that proof and use maximal disjoint intervals and triple enlargements, as in (4). This combinatorial covering has an absolute constant, not one depending adversely on lambda. Taking lambda=C_eta(\Xi+1)/n_0 discards at most eta n_0 sites and bounds **all** the indicated odd prefixes at the other sites by lambda*t.

For the selected caps of [large proportional failures](https://github.com/EvanDashRust/Conjecture-Killers/blob/c9a39dc9075957651a531ebafb959e5dca581ba0/Research/Erdos64/work/astra63/large_proportional_failures.md), put H_j=h/64 for each selected actual raw term, where h is the run size. Its minimum translation to cap price is d-e_j<=d=o(h), so eventually H_j+d-e_j<=h/32<=L_I/3. Fix other raw terms at their actual minima. The parity mapped to an odd cap price has count
\[
                       K_{\sigma_j}\le C_\eta H_j(\Xi+1)/n_0 .   \tag{7}
\]
This is independent of whether the selected raw is comparable-scale or much larger than H_j. On the comparable-scale subfamily which reaches the fixed dense receiver outcome with uniform positive proportions and density constant, (1) now yields a local receiver of logical degree >=c H_j exp(c n_0/(\Xi+1)), with the descending raw bank too. If there are Omega(R) such actual disjoint raws (one may choose one per qualifying cap) with these uniform hypotheses, h/sqrt(R)->infinity gives a total physical order and private bounded-band cycle bank of size
\[
                 \omega(R^{3/2})\exp(cR/(\Xi+1)).
\]
Here the factor omega expresses the diverging ratio of h to sqrt(R), not a new estimate on Xi. We have not proved that many selected raws choose this particular branch. In a row where actual holes are O(K_circ), the exponential factor is exp(cR/K_circ); the general hole bound presently available is only o(R). No unwarranted identification of these two K scales is made.

## 7. Controls and frontier

[Receiver632.js](Receiver632.js) and [receipt](Receiver632-results.txt) verify 10,000 serial interval tests, 333,486 interval absorption steps, 509,794 synthetic raw arithmetic inputs, 10,000 price-window tests and 1,001 nontrivial sparsity-quantile tests. The first 100 serial sums were enumerated exactly. These tests do not verify the upstream graph/limit arguments. No Lean verification, no absolute bound on degree or N, and no claim that a proportional interval failure automatically gives a sparse-parity raw. The next target is a genuine contradiction to the now exponentially concentrated y-slot bank, or a transfer from the new smaller-scale failures to a well-founded descent.

Team heads: Mabel c9a39dc9075957651a531ebafb959e5dca581ba0; Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf; Eastern 55ced8de339b97fe1ba9069918c8357455269cb4.
