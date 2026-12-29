# Pass 467 — Large V activations force bounded physical equality collars

29 December 2026 UTC. Return to the upper-vertex-vise programme using Mabel's new [linear true-minimum gaps and quadratic circuit prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/66d3fc0852a29bdca922bd42b2ed090c4c7f695d/Research/Erdos64/work/astra63/v_minimum_prices.md) and her companion [signed-gap descent](https://github.com/EvanDashRust/Conjecture-Killers/blob/66d3fc0852a29bdca922bd42b2ed090c4c7f695d/Research/Erdos64/work/astra63/signed_gap_descent.md). This pass strengthens physical size conversion and isolates every sufficiently large *activated interval*, not only an extremal counterexample to an activated price estimate. All claims are written consequences of the stated inputs. The unrestricted ceiling remains open.

## 1. Physical order directly from physical circumference

Let G be an actual finite connected dyadic-free graph of order at most the one-defect minimum N. Let S be nonempty and contain all sites of degree below three in G. For the following count it suffices that no nonempty graph of minimum degree at least three occurs in G at an order below N, or at its full order when G has a low site. In particular it applies whenever |G|<N, the case used here.

There are at most 2|S| components of G-S. To verify this retain these open components with their full incidences into S, omitting links inside S. Every open vertex has its full degree at least three. If any open components remain, some boundary vertex with an actual incidence must have degree at most two by the one-defect order test (otherwise every retained site is full). Remove this boundary vertex and all components incident to it, at most two. The remaining components still have all incidences to the remaining boundary sites. Peeling counts at most two components per original boundary site. This proof needs no degree bound on the boundary.

Use the [treedepth-versus-circumference theorem of Briański, Joret, Majewski, Micek, Seweryn and Sharma](https://arxiv.org/abs/2211.11410v3): a 2-connected graph of physical circumference c admits an elimination forest of height at most c, with every edge between comparable sites. Restrict the forest to the vertices outside S by keeping the nearest remaining ancestor. At each level, nodes of that level lie in distinct connected components of the graph remaining after the marks and all earlier levels have been removed; incomparable descendants cannot have an edge between them. Applying the preceding component count increases the marked set by at most twice its size at each of the at most c levels. Hence
```
                    |G| <= |S| 3^c .                           (1)
```
For an ordinary body below N, choose its two bivalent poles as the marks. This gives |G|≤2·3^c. If only a true terminal-path maximum p is known, then c≤2p: link the two roots to different first hits on a longest physical cycle using two disjoint approaches (trivial ones permitted), and take the longer arc. Thus |G|≤2·3^(2p). This improves the older conversion using a quadratic bound on longest simple paths. The component-count argument is the one already used in the research archive; using the stated elimination theorem directly avoids the heavier path coverage estimate.

## 2. Quadratic *physical circumference* gives a smaller conditional vertex ceiling

Let Y be an actual ordinary body strictly below N with a physical derivation whose maximum opened logical circumference is M≥3. Suppose every proper raw occurrence in that derivation satisfies V, the existence of an actual interval [l,2l+1]. The root need not pass V or W. By Mabel's new theorem, every logical circuit in every opening has summed **true slot maxima** ≤C M² for an absolute, unevaluated C, and all circuit minima and absolute menu gaps are ≤K, where K can be taken as floor(P+M/2), P the first power of two at least 256M/gamma, with the fixed positive raw margin gamma.

Every simple physical cycle in Y is either contained inside a proper raw body or projects to a simple logical circuit in an opening. Indeed a traversed private slot is a two-terminal series expansion, and a cycle leaving it cannot re-enter through an already used anchor. A cycle contained in a single slot must be contained in one of its constituent nonbridge bodies, since the intervening joins are a serial chain. Iterating descends to an actual circuit; no virtual marker is part of that cycle. Consequently the new bound on **all circuits**, not merely a bound on the root's terminal price, gives
```
                      c(Y) <= C M²,
                      |Y|  <= 2 · 3^(C M²).                     (2)
```
In particular this holds even if the root passes both raw predicates. A direct conversion of the old quasipolynomial slot maxima by the old quadratic-path estimate was much larger. No numerical value for C is asserted. Under the separate [absolute V-circumference theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/66d3fc0852a29bdca922bd42b2ed090c4c7f695d/Research/Erdos64/work/astra63/v_circumference.md) (requires V on every strictly smaller admissible ordinary body, including fresh comparisons), (2) applies to an admitted body or the first V failure. It is a bound on the size of this class, not yet a uniform N bound for an unrestricted counterexample.

As an additional price improvement for a root that does not fail W, take a logical minimizing s,t path using slot minima. Its weight is ≤K, by taking two disjoint routes giving a logical circuit. Compare it with any logical terminal route Q. Follow the minimizing path and split it at successive hits on Q. Each span of Q between consecutive hits belongs to a logical circuit with the corresponding section of the minimizing path, or is just a common edge. Thus its sum of true max weights is ≤C M²; the common-edge case follows by a logical circuit containing that edge. The hit order can go backwards on Q, but summing all the spans covers every edge of Q at least once, since the first hit is s and the last is t. There are at most K sections. Hence the true maximum root through price is O(M³), improving the direct O(M⁴) bound for that case. Formula (2) is stronger for *order* because it already controls physical circumference. None of these deductions assumes relative gaps.

## 3. A linear finite arity test

For a logical circuit with j slots and k ordinary raw terms, let u be the actual number of unit edges and w=u-k≤j. Work with each charged menu X_i=1+A_i. Its chosen V interval is [a_i,2a_i], of width a_i=l_i+1≥2. The charged full-menu excess is
```
                     p_i-2d_i-1 >= 1                       (3)
```
by the positive raw margin and integrality. The circuit contains the charged sum of these menus shifted by w, and every actual interval in it has excess at most -3, by strict dyadic avoidance. Activating every term shows w≥3. Let G be the maximum consecutive gap of the k charged menus; take G=1 if k=0 or if all their gaps are at most one.

For any seed of terms with total chosen width at least G-1, reserve their actual V intervals, then absorb every other full menu: their successive translates overlap or abut. If G=1 use the empty seed. The resulting interval has excess exactly -w plus the sum of the unreserved charged full-menu excesses. Thus
```
          sum_{unreserved}(p_i-2d_i-1) <= w-3.            (4)
```
In particular there are at most w-3 unreserved terms. Put h=ceil((G-1)/2). If k≥h any h terms suffice as seed. If k<h the desired bound is automatic since j≥3. Hence the explicit arity inequality
```
                    k <= j-3 + ceil((G-1)/2).                  (5)
```
This uses no numerical value of gamma. It also holds with nonuniform individual widths if h is replaced by the number of largest widths needed to reach G-1. More strongly if q=k-w+2≥1 then the sum of the q largest chosen widths is at most G-2, otherwise they would be an admissible seed with too many unreserved occurrences. Because w≥3, q never exceeds k in this case. Thus for k≥2j the entire sum of chosen widths is ≤2G. In a low-arity circuit one huge activation may still escape, and we take it up next.

For the finite first-departure search in Mabel's V-circumference note, suppose the exact small-body catalogue has physical order bound J_0 and true raw maximum bound P_0 (these are distinct, merely P_0≤J_0-1). With G≤max(1,P_0-1) and the existing bound B' on the order of a departing rigid skeleton, every one of its slots is on a simple circuit of at most B' edges. It contains at most
```
                    Q' = B'-3 + ceil(max(0,P_0-2)/2)           (6)
```
raw children, instead of the earlier quadratic-in-J_0 arity bound. If the catalogue is empty all nonbare slots are absent. The previous region- and threshold-sentinel tests remain unchanged. Enumerating the physical departing openings through B'+binom(B',2) Q'J_0 suffices for this arity step, with the real joins and order tests still enforced. This does not execute a threshold round, and B',J_0 must come from the earlier finite procedure for that chosen threshold.

## 4. Every oversized activation has a small actual outside

Use the same true gap bound K on the entire actual derivation, not a bound on an arbitrarily activated path. Take a proper raw child Z with a genuine interval [l,2l+q], q≥1, occurring within its parent's slot. Assume
```
                             l+q+2 > K.                         (7)
```
This includes any sufficiently large activated V interval, even if other activations on the same child are small.

Remove the entire raw body Z except its two poles, retaining every actual exterior edge of the parent. Call the residual terminal graph F with these two poles. Its exterior menu has **every absolute gap ≤K**. Indeed each actual return follows the flanks of the removed term to the original slot anchors, traverses a simple logical path avoiding the slot and marker, and then follows its other flank. The flank menus are independent sums of proper raw menus (gap≤K); any path menu contains all its baseline choices at true minima. In the fixed logical exterior graph connect any two simple anchor paths by replacing proper sections one at a time; at their minimum weights, numerical differences are bounded by the sums of minima on single logical circuits, hence ≤K. On each path varied raw choices likewise give steps of size ≤K. This connects the union of actual prices with steps of size at most K. This exterior extension of the true-minimum switching proof is valid with identifications and with cutvertices; no 2-connectivity of F is asserted yet.

When any return price x is closed with the actual interval on Z, strict dyadic exclusion says
```
          D-l+1 <= x <= 2D-2l-q-1
```
for some power D (allow 2 below the cycle range). Between successive such dyadic bands the endpoint difference is l+q+2. By (7) and the exterior gap bound, every return must occupy **one** such band. Hence, with d',p' its true extrema,
```
                 d' >= D-l+1,
                 p' <= 2D-2l-q-1 <= 2d'-q-3.                 (8)
```
There are at most four terminal deficit units in F: the two original parent bivalents and at most one for each now-exposed pole of Z. If either pole is not a leaf there are at most three. The [site-deficit theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/66d3fc0852a29bdca922bd42b2ed090c4c7f695d/Research/Erdos64/work/astra63/site_deficit.md) gives p'≥2d'-3 in that case, contradicting (8). Therefore both poles are leaves. They have distinct inward neighbors (if coincident then d'=p'=2 contradicts (8)). Remove both leaves. Their two neighbors become the terminals a,b of F0. Its terminal deficit is at most two. Its true extrema satisfy p0=p'-2, d0=d'-2, so p'≥2d'-4 by the same theorem.

In particular q≥2 is impossible in (7). For q=1 every comparison is an equality:
```
           p'=2d'-4,    p0=2d0-2,    l=D-d'+1.               (9)
```
The site-deficit equality accounting requires a single nonbridge block in the remaining terminal block chain, with exactly two internal bivalent sites. There are no parts hanging off that chain in F: any such part has just one attachment to the chain and neither pole in its interior, and is still separated by that site in the original 2-connected parent. The child Z attaches only at its two poles on the chain, so it cannot repair this separation. Thus F0 itself is 2-connected, with both new terminals of degree at least two and exactly two other bivalent sites. This proves a physical equality collar, extending the [prior one-unit equality alternative](https://github.com/EvanDashRust/Conjecture-Killers/blob/66d3fc0852a29bdca922bd42b2ed090c4c7f695d/Research/Erdos64/work/astra63/linear_activation_two.md#one-remaining-term) beyond the deepest high-activation test.

There is a uniform absolute bound on the order of F0. Indeed it has at most four low sites, order below N, d0,p0 satisfying (9). The [general signed-distance theorem](https://github.com/EvanDashRust/Conjecture-Killers/blob/66d3fc0852a29bdca922bd42b2ed090c4c7f695d/Research/Erdos64/work/astra63/general_signed_distance.md) gives an actual interval of excess at least kappa d0-eta p0-K_eta(z+1), with absolute kappa>0, every fixed eta>0 and z≤4. No interval has excess above p0-2d0=-2. Choose eta=kappa/4; this bounds d0 by 10 K_eta/kappa and p0 by 20 K_eta/kappa after enlarging K_eta to be positive. Its physical circumference is at most 2p0 by the two-terminal cycle approach, and (1) with its low sites as marks bounds its entire order absolutely. Write T0 for one such unevaluated bound, including the two removed leaf vertices if desired. This argument explicitly bounds the full **physical** collar, rather than a logical skeleton or just its smallest return. No numerical value for the signed-distance constant is known.

## 5. The child slot is genuinely unary, with its two unit flanks

The opening is rigid (proper V excludes parallel nodes by Mabel's argument). In an equality collar the slot containing Z cannot contain any other raw body. If it contained a serial sibling on either side of Z, either their joining identification would leave that pole of Z of degree at least two after removal, contradicting the two leaves, or a unit join would leave the sibling at the end of the remaining flank. That sibling would then be a nonbridge block in the trimmed F0 attached to the rest only at its opposite pole. The rest contains a genuine alternate logical route between the slot anchors (the slot lies in a circuit of the opened rigid skeleton of length at least three), so trimming the two immediate pole leaves does not remove it. This contradicts that F0 is itself one 2-connected block. There are therefore no siblings.

Both flanks are unit edges, not identifications. If the pole of Z were identified with a logical anchor not incident with the removed marker, at least two other logical incidences and hence two actual incidences would remain (the completed skeleton is 3-connected and has degree at least three). That pole could not be a leaf. If the anchor were a parent terminal at a marker end, its two inside-child incidences plus at least one additional actual exterior incidence would exceed the parent's required degree two. Hence neither identification is possible. This also shows that the genuine child slot and the marker have disjoint ends: if they shared an anchor, removal of the unit flank would leave a parent bivalent terminal of degree one in F0, contradicting its equality block property.

Consequently the two internal spares of F0 are exactly the original parent terminals; all other vertices outside the two new roots a,b retain their actual full parent stars. A high activation in a child is attached to its parent by a **single-child collar of bounded physical size**, with disjoint marker and slot. The other actual slots may contain ordinary bodies, but all those physical vertices are within the absolute bound T0. If the two roots a,b also have degree two in F0, the [four-bivalent equality reduction](https://github.com/EvanDashRust/Conjecture-Killers/blob/66d3fc0852a29bdca922bd42b2ed090c4c7f695d/Research/Erdos64/work/astra63/four_bivalent_equality.md) additionally classifies it as the chorded hexagon or the two-one-spare construction. We do not apply that classification if a root has higher degree.

## 6. A bounded clock of consecutive giant activations

Suppose a chain of proper actual occurrences all have such V intervals with l above max(K,T0+10), increasing T0 to cover the uniformly bounded exterior. Every parent maximum in this chain must traverse the chosen child: a path avoiding its interior uses only the bounded collar, whereas a path through it can realize its large l. At a step of this actual maximizing chain there are no other large children. All possible advances through the collar have bounded actual cost. The [nonplain-step and two-cap constructions](https://github.com/EvanDashRust/Conjecture-Killers/blob/66d3fc0852a29bdca922bd42b2ed090c4c7f695d/Research/Erdos64/work/astra63/general_pole_geometry.md#a-maximizing-descent) give a pair of advances u_i,u_i+epsilon_i with epsilon_i=1 or 2, a positive joining path price x_i, and a position e_i with 0≤e_i≤u_i. All these numbers are at most a common absolute integer T. The path joining the two reference tracks exists in the connected physical exterior, and its bounded cost follows from the full collar bound. The two caps are used on separate occasions.

With F_i the sum of all preceding lower u_j and z_i=F_i+e_i, for i<j the real nested simple cycle prices include
```
 x_i+x_j+z_j-z_i + sum_{i<h<j} {0,epsilon_h}.                    (10)
```
The price variants are independent only on these genuine nested through routes. No virtual marker is used as a physical cap.

Choose a power D≥32T². If there are at least 2D+1 steps, take the first starts F_i at or beyond 0, D-4T, 2(D-4T). Their overshoots are at most T. Two have the same parity of x_i+z_i. For this pair the baseline in (10) is even and is between the corresponding power D or 2D minus 10T and that power itself. There are at least D/T-6 intervening independent one/two changes. Their even sums contain every even number from zero through at least D/T-7 (pair ones, use twos individually), enough to reach the required power. This is a contradiction. Thus the number of **consecutive** giant-activated child nodes is absolutely bounded, independent of M or the sizes of the child interiors. Large activations can still be separated by ordinary nodes, and the constant T is not numerical. This is a finite clock applied to the new bounded physical collars, not an asserted general bound on the derivation depth.

## 7. A small fixed-collar screening test

For a collar F0 as in §5, compute R=2+L_{ab}(F0), its exact exterior return menu. Compute U: the external advance menu for parent terminal paths traversing this single child, namely two unit flanks plus the lengths of disjoint s,t-to-a,b paths in F0 in either pairing. This is finite data of the bounded collar. Any path through the child has length in A(Z)+U; paths avoiding it have bounded length. Every r in R closes independently with every child passage to a real cycle. Hence if an integer z belongs to
```
                     intersection_{u in U} (u-R),              (11)
```
all through-child parent paths avoid the shifted lengths D+z for powers D≥4. A high V interval cannot avoid all these lengths when |z|≤3: for any integer l≥8 the interval [l,2l+1] contains some such shifted power. To verify, choose the first power D≥l. Unless l is itself a power, D≤2l-2. For positive z≤3 this gives a point in the interval; for negative z≥-3, if D+z is below l then D-l≤-z-1, and 2D+z lies within [l,2l+1]. The equality l=D obeys the same check. Thus a collar meeting (11) with |z|≤3 cannot have a high V activation in its parent at all. In particular if U⊆R, z=0 works.

The chorded-hexagon equality example has R={5,6}, U={5,6} with the prescribed four ports (verified by explicit disjoint-path enumeration), so this collar permits no consecutive high activation. The independent small graph control enumerates all labelled square-free 2-connected exteriors through seven sites with the two specified internal bivalents, arbitrary root degree at least two and p0=2d0-2, then checks their actual R and U. All four labelled equalities in this range passed z=0; all four also become 3-connected when marker and child edges are restored. This is not an exclusion of the large two-one-spare equality templates. The new finite collar test is an avenue to shorten or exclude the intermittent equality chain without extrapolating from the hexagon.

## Verification and status

See [controls](Pass-467-controls.js) and [receipt](Pass-467-controls.txt). They independently check the small equality exteriors and exact linking menus, band separation, shifted-power lemma, arithmetic arity inequalities and bounded-clock construction. The treedepth theorem is externally published; the graph pricing, signed-distance and comparison inputs are Mabel's cited written results. No new Lean closure or full threshold evaluation is claimed.

**Active obstacle:** either evaluate the finite V departure test with the sharpened physical and arity bounds, or eliminate the genuinely negative relative-to-minimum raw surplus identified in Mabel's new signed-gap descent. Large positive activation intervals now require bounded exact collars, with no indefinitely long consecutive chain of giant activations. The large logical circumference outside the licensed V class and intermittent collars remain open. This is a smaller and cleaner conditional search, not an absolute vertex ceiling for unrestricted Erdős–Gyárfás.
