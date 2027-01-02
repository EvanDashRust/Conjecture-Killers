# Pass 914 — Leviathan: packing concentration reduces the bottleneck to a bounded-label physical test

Pass913 normalizes asynchronous gaps across arbitrary label cuts and carries every actual exterior bank. The many labels appearing after descent cannot themselves be used to pay an arbitrarily large error in a bounded-ratio state when proper paths have small packing number. Pass874's real concentration theorem now permits retention of only a bounded number of label names, preserving one exact transverse minimum and losing ordinary stars only at a small real separator. The guarded prescribed-cut theorem then forces a **linear packing number**, independent of the original number of labels. Alternatively a bounded packing state contains a genuinely smaller bounded-label high-ratio component visited by the selected shortest route.

## 1. State and actual packing

Use a state of Pass913: U connected full ordinary open region of true minimum H (at most its original defect), true L contacts, strict closed order below N. Every distinct pair has an individually realized exterior interval, with uniform debt upper bound F. Write D_* for the maximum over nontrivial label cuts of the least actual transverse proper price, P for the actual maximum of all proper prices. Every interval of proper prices for any given pair has signed excess at most F: otherwise joining to its own exterior interval gives a genuine interval of simple cycle lengths of nonnegative excess, hence containing a dyadic. This implication needs neither a common exponent nor a simultaneous family of outside paths.

Let q be the maximum number of actual proper paths with pairwise disjoint ordinary interiors; the endpoints may repeat. The packing is over all proper paths, not just those crossing a specified cut or in an indicated price band.

Use [Pass874 Theorem A](Pass-874.md#1-an-exact-structural-theorem-no-order-inputs). There are actual ordinary sites S, |S|<=q, and exceptional actual labels X, |X|<=3q, such that every proper path involving any label outside X meets S. In particular **each component of U-S seeing an outside-X label sees that one label only**. Indeed otherwise a proper path between its two different contacts would avoid S. This theorem is finite graph geometry, with no degree, order or path-power dependency.

## 2. Retain one real cut-minimizing path with all relevant stars

Choose a nontrivial cut A|B attaining D_* and an actual minimum transverse proper path Q of price D_*, with true ends x,y. Its ordinary interior visits at most q+1 distinct components of U-S (possibly fewer, because it may return to a previously visited component). Let V be the union of these actual visited components and all sites of S. Keep every true old label of the visited components, and x,y if they are incident only at S. Denote this label set L'. By the preceding component property each visited component adds at most one label outside X, so
```
|L'| <= |X| + (q+1) + 2 <= 4q+3.
```
Omit all incidences from S to labels not in L'. Retain all ordinary edges between the selected ordinary sites and all incidences to L'. Every retained ordinary vertex off S has its entire H star: its component is included whole, has no ordinary neighbors outside the selected components except in S, and every one of its exterior labels is present. Thus at most q sites lose incidences in the ordinary region, and with the original possible defect there are at most q+1 low sites.

If the open part is disconnected, retain the connected component containing the entire ordinary portion of Q. There is such a component because the whole actual Q was retained and its open part is a path. Discarding the other connected components creates no additional ordinary loss; discard unused labels. Let U' denote this connected test and L'' its actual labels. Its order including labels is still strictly below N, and |L''|<=4q+3. Use the restriction of the original cut A|B to these labels: both colors occur at x,y. Every actual transverse path in this test was already a path in the original U test, and Q is retained, so its **exact transverse minimum remains D_***. Its transverse maximum P' is at most P.

This differs from just selecting two labels of a high-arity receiver and charging their lost degree. All incided stars off a real separator survive, without a port-degree bound. Nor does it assert that any chosen cut-minimizer is maximal or that the resulting region is itself a global minimum. The ordinary test on U' may have several low S sites and we count them explicitly.

## 3. Linear physical packing pressure at bounded bottleneck ratio

Apply Mabel II [radial_cut_power §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/3d35fae053c415d094aadb4032dbd22f48cdc946/Research/Erdos64/work/mabel_ii/expansion/radial_cut_power.md#1-result) to the actual U' with its retained cut. Its statement, retaining the named guarded signed-interval dependencies, supplies some actual cross pair uv and full integer interval of proper prices with excess
```
E_uv >= gamma d_uv - eps P' - C_(alpha,eps)(1+z'+|L''|^alpha)
```
for every fixed positive alpha,eps, with gamma>0 and constants independent of N. The pair is not necessarily the original x,y. Use alpha=1 and d_uv>=D_*; z'<=q+1 and |L''|<=4q+3. All proper intervals in the reduced test also occur in the original test. Its own true exterior bank (not necessarily the x,y bank) therefore gives
```
F >= gamma D_* - eps P' - C_eps' (q+1).             (1)
```
This holds without any polynomial bound on the original number k of distinct labels. It uses only the actual packed-path separator and one preserved transverse minimum, not an assumed packing of the signed intervals themselves.

In a normalized state with F<=eta D_* for eta<=gamma/4, and P<=R D_* at a fixed R, take eps=gamma/(4R). Then
```
q+1 >= c_R D_*,                                  (2)
```
for a positive constant c_R depending only on R and the guarded finite-test constants, not on N, k, degree, physical order, or bank width. Equivalently along q=o(D_*) the actual maximum divided by D_* is unbounded. The degree-cut and arity reduction of §2 is unconditional finite graph geometry; (1)–(2) retain Mabel's guarded prescribed-cut interval input. Thus the bounded-bottleneck-ratio alternative of Pass913 can no longer escape solely by choosing a superpolynomial number of labels with concentrated proper paths. It must have linearly many genuinely compatible **ordinary-interior-disjoint proper excursions**. They need not have their endpoints on the chosen cut, and need not yet lie on one old cycle.

## 4. Bounded packing forces a real bounded-label high component on the shortest path

There is also a more physical localization. In the same low-debt denial with D_* growing and q bounded, (1) for arbitrarily small fixed eps proves P'/D_*->infinity for the **retained** test U', not merely the original U. Every proper path through U' splits at successive visits to S into at most q+1 nonempty ordinary excursions in the components visited by Q, plus at most q+1 true edges entirely at S and its exterior endpoints. Count an edge touching a component with that component's excursion. In a path without any such excursion, the price is at most q+1. A longest path at price P' therefore yields an actual used component V0 with a proper price at least
```
(P'-q-1)/(q+1).
```
Keep V0 in full with *all* its original H contact labels: each lies in S or among its own original exterior L contacts. By the packing concentration theorem the latter are either a subset of X (size at most 3q), or a single label outside X. Thus the new closed physical test has at most 4q+1 distinct contacts, order at most the original strict test, and all ordinary stars restored except the possible old defect. It is a strictly smaller ordinary region when S is nonempty (as in the high-packing-rank case here; q>=1 and the proof of a huge P' used S or a single component). More precisely if V0=U because S is empty, then that component already has at most 3q original labels and no reduction is claimed in this degenerate case.

Since V0 was visited on Q, one actual Q excursion from its contacts has cost at most D_*. Hence its all-pair minimum D_V<=D_*, and its maximum satisfies P_V>=(P'-q-1)/(q+1), giving P_V/D_V->infinity when q is bounded. This is a genuine bounded-contact, high-ratio physical component touching the chosen shortest transverse route, independent of the original owner arity. Its two extrema need not have the same pair.

One exterior pair survives even if Q visits V0 several times: take its first entry and last exit contacts c,d on Q. They are distinct because Q is simple. The two exterior Q tails are disjoint from all ordinary V0 sites. Concatenate them with the inherited x,y exterior interval to obtain a true c,d outside interval of unchanged width and debt at most F+D_*. If Q enters V0 just once, the actual Q piece also gives d_cd<=D_*. With repeated visits we do not assume that the first-to-last proper minimum is at most D_*; nor do we identify the inherited pair with the pair of maximum. This localization does not license a whole all-pair descent with small signed debt without those additional support and price checks.

## 5. Status

The normalized owner now has sharper separated branches. Under the named signed input, bounded bottleneck ratio requires linear **physical** excursion packing, not just many labels. When packing stays bounded, the expensive part can be concentrated into a real bounded-contact full-star component on the shortest transverse route, with at least one inherited real exterior interval. Unbounded proper ratio with growing packing, and compatible activation of the resulting detours on one old cycle, remain open. BC-WEAK, BC-STRONG and Erdős #64 remain open. No uncontrolled higher-order bound or BC-dependent theorem is used in the finite retention argument.

[Controls](check_pass914.js) and [receipt](check_pass914.txt) enumerate all proper paths, maximum ordinary-interior packing, the concentration separator and a true cut-minimum route on small artificial graphs, and verify the retained ordinary stars and label bound. The controls intentionally do not certify signed interval existence or the hypothetical minimum.
