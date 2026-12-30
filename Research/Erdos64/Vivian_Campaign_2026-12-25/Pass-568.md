# Pass 568 — weighted minimum-price repulsion and same-test inheritance

30 December 2026 UTC. Strengthens the general isolated-side price reduction and the descent into actual constituent bodies. No unconditional ceiling or new Lean closure.

## 1. Source frontier

[Mabel's restart 38](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/ViseRestart38.md) still prioritizes the general ceiling. In [dense private descent](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/dense_private_descent.md), for fixed J,delta the isolated-side density charge can mark just y-slots whose true maximum p>J and interval excess e(A)<delta p, keeping the other slots in full. The marked true-slot comparison bounds
```
sum n_i <= B(J,delta)(1+|S|+|Y|+#sides+sum failed_slot_count_i).
```
Almost every long side needs a positive fraction of failed slots for each fixed test. Iteration through actual rigid descendants at that test ends in a fixed price window J<p<=T(J,delta); there are superlinearly many private stopped slots on a growing isolated family. This is a volume and finite-type obligation, not itself a contradiction. The fraction need not stay positive as J grows. A second new reduction, [local congruence at the gate](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/local_congruence_gate.md), excludes fixed translated gcd-one-or-two menus reaching the same actual S label. Different price intervals can have different moduli; it does not imply full congruence. We retain these caveats.

Here take one actual bare isolated side E with its occupied receiver y and n=|E|. As in [Pass 566](Pass-566.md), after negligible losses it has h>n/(2C) distinct bases of genuine nonbare y slots, for absolute C. E is connected, h diverges, and every nonbare y slot is kept whole in its physical comparison. The bases need not be on the original gate-to-y path. Write p_i,d_i for the true maximum and minimum of slot i, and e_i for its largest consecutive interval surplus (upper endpoint minus twice lower endpoint). Put
```
                 Lambda_i=d_i+e_i >=0,
                 mu_i=d_i+max(e_i,0).
```
These are actual mathematical prices. All comparisons are strictly within the order license of the qualified opening and its ordinary descendants.

## 2. A smaller-or-equal price neighbor and a minimum-price budget

Fix any real bare spanning tree of E. For different marked bases i,j use its unique bare connector of length q. Two whole slots plus this connector are a genuine simple circuit through the occupied y, not a walk using many slots at y. Thus [short-route agreement §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/short_route_agreement.md#1-the-cost-of-a-circuit-union) for this actual even edge set gives, for every fixed eta>0,
```
gamma(d_i+d_j+q) <= eta(p_i+p_j+q)+C_eta(q+2),             (1)
```
with absolute gamma>0. Here the two slot prices are whole physical maxima/minima and the q connector edges are real units. The pair's logical edges count q+2. No assumed comparable-price class is needed.

For a distance cutoff D>=2 call a base isolated in price order if there is no other base of price maximum at most its own within tree distance D. Any two such bases are farther than D: otherwise the larger-priced one (or either if equal) has the required neighbor. When there are at least two, from each take an initial floor(D/2)-edge segment of a tree path to another isolated base. These segments are edge-disjoint by distance. Thus the number of isolated bases is at most
```
                       max(1,(n-1)/floor(D/2)).             (2)
```
Unlike thinning into dyadic price classes this pays neither the number of classes nor the number of distinct slot maxima.

Take any threshold P0 tending to infinity and D=floor(sqrt(P0)). For every base with p_i>=P0 except the set in (2), choose a smaller-or-equal-priced neighbor j with q<=D. Dividing (1) by p_i gives
```
gamma d_i/p_i <= 2eta + (eta+C_eta)D/P0+2C_eta/P0 .
```
As P0 grows, then eta tends to zero, the minimum ratio vanishes uniformly. Since h>n/(2C), the exception count divided by h is O(1/D+1/h). Thus **all but a vanishing fraction of all marked bases** with true maximum tending to infinity have d_i=o(p_i), without assuming there is a dense dyadic price class. This does not imply a high-price subset of vanishing relative density has a surviving member.

There is also a weighted version that avoids the choice of P0. Fix eps>0. From (1) choose eta<gamma eps/8 and rho>0 small in terms of eps,C_eta. For sufficiently large p_i, a base with d_i>=eps p_i cannot have a base of price <=p_i within distance rho p_i: the right side of (1) would be strictly less than gamma eps p_i. For example decrease rho until (eta+C_eta)rho<=gamma eps/4, and choose p_i so large that the additive constant costs at most gamma eps p_i/4. The conclusion holds for every maximum above that fixed threshold, not just within any one class.

Therefore among those high-minimum bases, distinct i,j have distance greater than rho max(p_i,p_j). If at least two are present, allocate from each floor(rho p_i/2) initial tree edges toward another such base. The segments are edge-disjoint, since their lengths sum to at most rho max(p_i,p_j). Enlarge the price threshold so each allocated length is at least rho p_i/4. Then
```
               sum of their maxima <= 4(n-1)/rho.           (3)
```
If there is only one such base charge it separately, with no bound on that one maximum. Including prices below the fixed threshold costs O_eps(n). This establishes a *linear price budget* for all high-relative-minimum slots apart from at most one, not just a count of large slots.

## 3. Both minimum and interval excess are small

[Pass 567 §4](Pass-567.md) proves that the sum of all positive e_i over any side is at most n-1 when at least two positive sites exist. This is the true interval-surplus packing on its bare spanning tree. Thus the sum of the maxima of slots with e_i>=eps p_i is at most (n-1)/eps, again with at most one exceptional slot if there is only one such site. Combine with (3), using eps/2 in the two separate tests. Apart from at most **two exceptional slots per side**, all slots with mu_i>=eps p_i have
```
                       sum p_i <= C'_eps n .                (4)
```
This is a combined minimum-plus-surplus price budget, with the two exceptions explicitly retained. The constants depend only on the physical comparison and chosen eps. In particular, if the aggregate price of its y-slots after removing the exceptions is superlinear in n, all but o(aggregate price) of that weight can be made to have mu_i/p_i small by first fixing eps and then decreasing it. This is conditional on that aggregate-price regime; it is not inferred solely from growing order n.

For the count version, set e_i^+<sqrt(P0) by excluding at most 1+(n-1)/sqrt(P0) sites, using Pass 567. Together with (2), this shows **almost every large slot by count relative to h** has simultaneously
```
                     d_i=o(p_i),    e_i^+=o(p_i),
                            Lambda_i=o(p_i).                (5)
```
No dense class of comparable maxima is necessary. The count and weighted versions are complementary. The exceptional sets have not been assumed negligible relative to Mabel's much sparser diagonally chosen failing slots: B(J,delta) can grow without a rate, so we cannot assert that these bounds preserve every such smaller bank.

## 4. Exact inheritance to the heavy raw constituents

Unpack a slot satisfying (5) into its actual serial list of ordinary raw menus P_l, with total units u, true maxima p_l, minima a_l, and interval excesses E_l. Write P=sum p_l, p=P+u. By [private rigid descent §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/private_rigid.md#2-exact-hereditary-accounting), Lambda=d+e is nonnegative for each menu (its minimum singleton suffices), and superadditive on genuine independent serial sums, units cancelling when the minimum is added. In particular
```
 u+sum a_l=d=o(p),
 sum E_l^+ <= sum(a_l+E_l) <= Lambda_A=o(p).
```
Thus **the total raw maximum weight on constituents whose minimum or positive surplus is at least eps of their own maximum is o(p)** for every fixed eps>0. The assertion comes from the exact sum of all minima and the nonnegative Lambda accounting, without any assumption about how many terms occur.

Combine this with [Pass 567 §5](Pass-567.md). For each fixed eps>0 a non-rich large slot has a list of at most K(eps) genuine raw constituents whose maxima carry > (1-eps)P. Since u=o(p), this is almost the same proportion of p. Discard the members of that list smaller than eps*p/K; their total is at most eps*p. The remaining list carries at least (1-3eps)p for sufficiently large p, each member having maximum at least eps*p/K. The preceding sums now show that **every retained macroscopic raw constituent individually has both vanishing minimum ratio and vanishing positive excess ratio**, uniformly. The body choices are the actual children of the old slot; they are not artificial copies. This sharpens the earlier possibility of a dominant constituent whose minimum might secretly dominate its own price.

## 5. Same fixed interval test passes up from a macroscopic constituent

This statement does not require (5). Fix J>=1 and 0<delta<=min(gamma_0,1), where gamma_0 is the absolute ordinary raw margin coefficient. The ordinary bounds in [cardinality prices §§1–2](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/cardinality_prices.md) include
```
                        p_l-2a_l >=2+gamma_0 p_l
```
and the uniform gap theorem of Pass 567. An actual slot fails the same fixed test if p>J and e(A)<delta p. Define the **charged body test** on the actual raw body j by testing its numerical true menu P_j+2, namely its two outer leads. The leads may or may not be present in the original slot. This is a translated menu test, not a new physical comparison with unlicensed extra vertices.

For every fixed alpha>0 and sufficiently high p, **every raw constituent with p_j>=alpha p of a failing slot must itself fail the same charged test**, without multiplying delta on descent.

Indeed p_j+2>J eventually. If the charged test passed then
```
                       E_j >= 2+delta(p_j+2).
```
Its attaining interval has width at least delta*p_j, hence >=delta*alpha*p. The vanishing gaps theorem, uniformly for raw bodies with two bivalent roots, gives all other constituent gaps o(p) (apply a fixed tolerance to p_l<=p and then increase p). Thus adding each other actual independent menu to that interval fills all translates from its minimum through its maximum. Add the actual u units. For k constituents the resulting interval surplus is at least
```
E_A >= 2+delta(p_j+2)+sum_(l!=j)(2+gamma_0 p_l)-u
    >= delta p + (gamma_0-delta) sum_(l!=j) p_l
               +2k+2delta-(1+delta)u .
```
The last two terms together are nonnegative, since u<=k+1 gives
```
               2k+2delta-(1+delta)u >= (1-delta)(k-1)>=0 .
```
This proves E_A>=delta p, a contradiction. Notice the +2 charged-lead margin is essential for a single-constituent slot. The bare price increment is never treated as a new internal menu.

This is an exact fixed-test inheritance for each macroscopic serial constituent. In the dense-side positive-count regime of Pass 567, the test-failing large slots whose maxima are concentrated on a finite heavy list therefore pass essentially their entire maximum weight to genuine raw roots failing the **same charged predicate** (taking eps arbitrarily small). No claim is made that a body with virtual outer leads is an actual stopped slot of Mabel's terminating forest. It is the correct singleton arithmetic test at a raw root. In particular this statement does not replace the need to exclude all finite stopped types in Mabel's test window.

### Weighted strengthening: almost all raw maximum weight fails the same charged test

In fact for strict 0<delta<min(gamma_0,1) the charged failure conclusion holds in **weight**, without a macroscopic-constituent or heavy-list premise. Let G be the set of raw roots with p_j+2>J whose charged test passes. Let G_max be the greatest consecutive gap among all the actual constituent menus of this slot (take zero for a singleton). Uniform vanishing gaps gives G_max=o(p).

Keep the attaining intervals in all G roots and add them independently. If G is nonempty, their summed width is at least delta*sum_G p_j. If that width is at least G_max, absorb all other constituent menus by ordinary overlapping translates. The actual slot surplus after paying its true units is at least
```
delta sum_G p_j + gamma_0 sum_(j not in G) p_j
               + 2k + 2delta |G| - u .
```
Subtract delta p. The unit term is at least (1-delta)(k-1)+2delta(|G|-1)>=0, using u<=k+1. The other term is nonnegative. Therefore a failing slot must have
```
                         sum_G p_j < (G_max+1)/delta        (6)
```
(with the empty G harmless). In particular its total passing-large-root weight is o(p), even if no passing constituent is individually macroscopic.

Let S0 be the small roots with p_j+2<=J, and P0=sum_S0 p_j. Their max raw width is bounded by J; their summed width is at least P0/2 and summed cardinality mass at least beta P0. When P0 tends to infinity apply uneven interpolation. The independent menu of just these small roots has a consecutive interval with endpoint losses at most L0=12J/beta+1, and width at least P0/2-2L0. If P0>=2G_max+4L0+O_J(1), this interval suffices to absorb all other constituent menus. The full raw surplus gamma_0 P+2k, less actual joins u and at most 3L0 in endpoint losses, then exceeds delta p for all sufficiently large p, since gamma_0>delta, p=P+u<=2P+1 and 2k-(1+delta)u>= (1-delta)k-(1+delta). Thus the small-root weight is at most 2G_max+O_J,beta(1)=o(p) for high failing p.

Finally k<=P and u<=k+1. The sum of maxima over the **remaining roots** (p_j+2>J and charged failure) is P-o(p). This is almost all of the raw-maximum weight of every high failing slot at the same test (and at least (p-1)/2-o(p) of its full price). If in addition d(A)=o(p), then u=o(p), giving p-o(p) of the full price. This conclusion does not assume a dense high-price subset and avoids applying a small-relative-minimum result to an arbitrarily sparse failed bank. With the Pass 567 heavy-list result wherever applicable, it allows one to keep most of the actual maximum on boundedly many macroscopic roots passing the exact *failure* predicate. They are strict raw constituents, not hypothetical replacement spectra. The unresolved step is still to control the complete next rigid opening or exclude the stopped physical type.

## 6. A linear-or-shallow descent at a rigid body with tiny Lambda

Take one of the large raw constituents from §4, with true terminal maximum p→infty, minimum d=o(p), positive excess E^+=o(p). If its current actual opening is rigid, take a simple maximizing logical terminal route R and a minimum-price route B in that opening. Count the actual logical slots on these routes by r and b respectively. Since every slot has minimum physical price at least one, b<=d=o(p).

There are two possible subsequential regimes.

* If r>=c p for some fixed c>0, this rigid opening has at least c p original sites. At any fixed true-slot test (J,delta), [marked slot loss](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/marked_slot_loss.md) after marking the two poles and both ends of every failed slot yields n_Q<=B(J,delta)(3+2r_failed). Hence this particular actual rigid opening has Omega_(J,delta,c)(p) distinct failed child slots. This is linear in the true maximum of the raw body, not a logarithmic-power-reduced count.
* Otherwise, pass to r=o(p). Both R and B are short in the exact sense of [short-route agreement equation (2)](https://github.com/EvanDashRust/Conjecture-Killers/blob/96874485bf2068c99f8c067c5f52423e0b2627d7/Research/Erdos64/work/astra63/short_route_agreement.md#1-the-cost-of-a-circuit-union). Their symmetric difference is an even set with total maximum <=2p and o(p) edges. Thus its minimum sum is o(p), and the true sum of minima on R is at most d(B)+d(R triangle B)=o(p). Its actual serial menu A_R has maximum p, minimum o(p) and e(A_R)<=e(Q) (all its independent choices belong to the full terminal menu). Hence Lambda_R=o(p).

In the second regime unpack the actual slots of R into their raw children and true units. This is a longer list, not necessarily an ordinary single slot with u<=k+1. But u<=d(A_R)=o(p), and its sum of raw maxima is p-o(p). The concentration proof of Pass 567 works without the one-slot joins bound in this case: total raw margin is at least gamma_0 sum p_l, subtract u=o(p), and if the tail after a bounded number of largest terms carries a fixed positive proportion, uneven interpolation on that tail and absorption of the other menus gives a consecutive interval of surplus Omega(p). This contradicts e(A_R)^+=o(p). Thus essentially the whole price persists in a tight finite list of macroscopic actual raw children along the route. Their true minima and positive interval excesses are o of their own maxima, by the serial Lambda accounting of §4 applied to A_R. These are actual strictly smaller body occurrences. No artificial marker passage is used for the minimum route or the maximizing route.

Consequently at a large rigid body of tiny Lambda one can either reach linear branching of failed slots in a large opening, or move directly to a bounded list of macroscopic genuine children retaining both tiny-minimum and tiny-excess conditions. This is a one-step or fixed-finite-depth sequence statement; ratios can change over many depths. It does not prove an infinite branch inside one finite body, nor a uniform stopping price. A parallel opening is not asserted to satisfy this rigid comparison: a minimum and a maximum can use different alternatives whose excess/minimum disparity is not covered here. Mabel's genuine private rigid descent remains the available passage to a rigid body.

## 7. Controls and remaining work

Independent finite controls: 3,060 real tree/mark layouts tested the lower-price-neighbor separation (7,284 pair checks), weighted separation with 4,629 allocated tree edges, and 13,750 exact finite parameter cases of the charged-test slack inequality. These are controls of the geometry and arithmetic, not a replay of the physical comparison inputs.

Collaborator snapshots: Mabel 96874485bf2068c99f8c067c5f52423e0b2627d7 (restart 38 integrates the terminating private descent and local congruence); Clarence 83e99751b8085c296490ca4aa04f5306bbf27ccf, Eastern Front 55ced8de339b97fe1ba9069918c8357455269cb4 unchanged. The next pressure point is to preserve useful mass in the strict descent until a linear rigid opening or a concrete finite physical obstruction, or use true repeated stopped types in an actual circuit. The weighted bound (4) gives one way to handle dense failed banks without a dyadic-class multiplicity count, but does not assume that the total price after the two possible exceptional slots is superlinear. The unrestricted Erdős #64 ceiling remains open.
