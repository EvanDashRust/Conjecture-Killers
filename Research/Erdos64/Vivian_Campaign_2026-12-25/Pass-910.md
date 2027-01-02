# Pass 910 — Leviathan: common-cut metric replacement at every price scale, and the surviving arithmetic theta

Pass909 uses the initial three shortest-pair prices to build an actual cheaper donor star. Its lower cluster cutoff need not be the only useful scale. We can use the *maximum* prices as a metric too, and use truncated maxima at any common gap cut separated by the connector's actual shortest diameter. This yields a simultaneous replacement criterion even when the lower prices of selected upper clusters do not obey a triangle inequality. We also test the resulting complete family against a growing exact synthetic theta, which shows why the remaining step must concern physical graph geometry rather than still more independent numerical constraints.

## 1. Maximum and protected truncated path prices are metrics

In a connected actual graph C with three distinct real labels, write d_ij for the minimum simple pair path, D=max d_ij, P_ij for maximum pair path. For a maximal i,j path Q take a shortest route from label k to Q, stopping at its first hit v. This route has length r<=D: there is a shortest route to i itself of at most D. It has no other vertex on Q. Taking its union separately with the two tails of Q supplies actual k,i and k,j paths of total length P_ij+2r. These two paths are **separate** witnesses; they do not need to be simultaneously disjoint to bound maxima. Therefore P_ij<=P_ik+P_jk, and the three maxima constitute a metric.

More generally for any integer T>=D write m_ij(T)=max{p in L_ij:p<=T}. The same construction gives
```
m_ij(T-D) <= m_ik(T)+m_jk(T)             (1)
```
whenever the left side is defined, because both new paths cost at most m_ij(T-D)+D<=T. In particular if all three menus have no attained price in (T-D,T], their truncated maxima m_ij(T) form an exact metric. The result is purely physical, no assumption of density, common path, minimum-order inheritance or common high scale. A threshold equal to the whole maximum uses the unconditional full maximum metric above, whether or not this gap guard holds.

## 2. Use the upper endpoints, even when the chosen cluster minima are not a metric

Use actual three-bank theta setup and donor X of Pass909, with each bank pair central seed interval width W_ij>=0, A_i,B_i, C0=K^2, donor a,b,rho=b/a,w, nonnegative sigma_i=B_i-rho A_i when choosing least ratio. Sort every C pair menu into clusters separated by adjacent gaps >W_ij+1. At any full or common-gap protected truncated metric p_ij of §1 use the maximal cluster **within the selected prefix of that pair menu** ending at p_ij. Its lower attained price x_ij may fail the triangle inequality; no assumption on that array is needed. The exact old charged pair interval is
```
[A_i+A_j+C0+x_ij, B_i+B_j-C0+p_ij].
```
Let e_i=(p_ij+p_ik-p_jk)/2. By §1 these are nonnegative. Use the physical donor star of Pass909, this time put
```
t_i=floor((B_i+e_i-C0/2)/b).
```
For sufficiently long banks each t_i>=1, since B_i grows. Then
```
b(t_i+t_j) <= B_i+B_j+p_ij-C0,
a(t_i+t_j) > (B_i+B_j+p_ij-C0-2b)/rho.
```
Thus every new pair is contained in its respective old interval if
```
p_ij >= rho x_ij - sigma_i - sigma_j + H0  for all three,
H0=(rho+1)C0+2b.                         (2)
```
The same physical order test as Pass909 applies. This star does not require the three old pair minima or their high-cluster lower endpoints to be metrically compatible. It uses the disjointness of the opposite connector from all three removed banks and chosen actual C paths, not simultaneous use of any two C paths. Each new cross cycle lifts separately. All original possible low-site cases are as in Pass909.

The cost is at most 1+(w/b)(sum_i B_i + 3 max p_ij/2). In a **genuine 2-connected** extreme connector C of Pass907, with at most four internally low sites (three ports and possible q), Pass806's qualitative weak path theorem applied to one actual longest pair passage gives P_C=o(w_C) uniformly as its order grows. Indeed its closed order is <N, z<=4, and for every fixed gamma, P_C+1<=gamma w_C+C_gamma(1+z+1+w_C/N). No disputed finite-N exponent is used. In the extreme branch P_C/max_i h_i tends to infinity. Therefore the above physical replacement cost is o(w_C) uniformly over the chosen protected truncated scales, and its order condition holds eventually. For connectors containing long serial legs, check the actual order condition instead of importing this 2-connected application.

Consequently in a large extreme central block there must be a pair violating (2) at the top clusters of the three complete menus, AND at the selected clusters under **every** common protected truncation T. The obstructing pair may vary with T; we have not presumed a common exponent or common pair. In addition Pass909's exact integer three-interval solver may be applied to *any* triple of clusters with the appropriate actual order cost, not merely to metric endpoints. This is a finite test of all clusters once an actual menu triple is supplied. This extends the early-gap obstruction to arbitrary protected scales, without charging a maximum connector price as if it were a shortest distance.

## 3. An exact growing numerical theta surviving these tests

The following is deliberately a synthetic countercontrol, not a realizable graph or a counterexample to Erdős #64. Its purpose is to avoid spending indefinitely on the independent interval, cap and packet algebra after that algebra alone has been exhausted.

Give every bank h identical charged synthetic menus X=[3,8]_Z, h>=16, hence its pair extrema A=6h,B=16h. This type has a unit pair and finite additive margin b-2a=2. Assign the same L menu to every left pair, and same R menu to every right pair, so both endpoint arrays satisfy triangle inequalities. Choose power-of-two L>=64h, put L2=16L, M_L=floor(8 L2/5), and use left menu
```
[L,floor(8L/5)] union [L2-B-4,M_L].
```
Choose D>=64(M_L+B+2) a power of two, and another power Q>=D(h+16). Use this right menu for each pair:
```
union over Z in {D,Q} of [Z-L-A-1, floor(8Z/5)].
```
For any original pair cycle using either right cluster, its minimum is Z+1 (since the actual left minimum is L and the bank pair minimum A), and maximum <= M_L+floor(8Z/5)+B+2 < 2Z. Hence every original pair-cycle interval avoids dyadics, including every independent choice from either left cluster. Both connector spectra separately contain their small and large price possibilities. Right maximum/minimum ratio grows without bound even at the entire marked metric diameter; choose synthetic order parameters much larger than their highest actual prices so the weak path-order numerical bill is paid. This is not an assumption that these order parameters correspond to a genuine physical connector.

Every complementary three-arm cap of Pass907 has independent witness: the two left-half bank costs together are at most B+2 (allowing real join endpoints), so at shift 0,1 or 2 the price L2 minus that cost and shift is in the second left cluster. On the right Z minus its half-bank cost and shift is in its corresponding right cluster. Their dyadic scales differ strictly. Thus the witnesses exist at every interior cut and every binary cap; pair-specific ordinary-side closures also pass.

More strongly the example services **all** smaller-order reallocation comparisons among real-joined copies of the synthetic ordinary type (including any valid internal joining identifications). If the new total number of pieces is n' and c is the total identification count, a strictly smaller bank order with a notional fixed physical piece cost w>a=3 requires w n'-c < 3wh. If n'<3h the total charged minimum 3n'-c<9h; if n'>=3h the strict order inequality gives the same conclusion since c>w(n'-3h). Hence at least one pair's new charged minimum x is <6h=A. It is nonnegative for the legal chain model. For ANY 0<=x<A choose left price L and right price Z-L-x-2, which is in the actual-in-model interval by its endpoints. The shortened pair then has the dyadic Z. This covers all designated-pair transfers of identical packets in Pass908 (the designated active pair decreases its own minimum), not merely one chosen cut.

Finally, each W-connected cluster is relatively narrow at **both** connectors: with W=B-A-2C0 and C0=64, for either left cluster or either right cluster, its bank-extended interval has upper/lower ratio strictly less than 8/3 (by the explicit scale choices), so no nonempty repeated donor pair of this type can fit the interval from its minimum to its maximum. Thus the exact interval-based simultaneous tripod tests of Pass909–910 fail already at each pair, at the initial, top and intermediate cut clusters. The two-window menus also satisfy the elementary adjacent-gap headroom inequality P<=2a_prev+(23/8)W_tail+5 at their gaps (tail width at least 3/5 of the final power while its maximum is at most 8/5 of that power), and have high cardinality and the finite two-edge margin. No claim is made that this example satisfies every earlier finite physical theorem; in particular the connectors have no actual graphs, full stars, short-rank or incidence certificates.

## 4. Remaining physical question

The arithmetic model combines diameter-scale extreme prices, actual-in-model pairwise ratio margins, all ordinary packet deletions/reallocations, complementary cap witnesses and every single-cluster donor interval failure. So these particular tests cannot alone prove an absolute ceiling. The real missing theorem is to deny this many **narrow, well-separated physical cluster windows** in a connected three-port central block with very few damaged sites, or find a different physical replacement or descent. Mabel's new shared high-degree star and portal-joint results give possible ways to force full-star private support in such a cluster separation; their scale and approach guards must be actually proved, not assumed. BC-WEAK, BC-STRONG and Erdős #64 are open.

[Controls](check_pass910.js) and [receipt](check_pass910.txt) check exact upper-metric rounding and the growing arithmetic family, including safe original windows, both cap endpoints, shorter pair witnesses, donor failures and gap-shape inequalities. They are exact numerical/finite controls; the metric paths and physical comparison are the separate written arguments of §§1–2.
