# A second packing pays the blocked poles

2 January 2027 UTC. This gives the additional hypothesis of [PolynomialMarked](PolynomialMarked.md) by a fresh packing on the original graph. A site added in the second round does **not** need to be treated as a new blocked pole. This is what stops the iteration.

## 1. Physical statement

Use exactly the support and uniform bounds of [PowerBlockers §1](PowerBlockers.md#1-statement). Thus H is the 2-connected one-defect minimum of order n, Y is an actual subgraph completed to a 2-connected graph by pq, \(v=|Y|\ge3\), S is an exterior set of size s, and z exceptional Y sites cover every omitted incidence other than edges to S. Let k count distinct nontrivial p,q prices in Y. Then, at fixed disjoint-path and all-name inputs,
\[
 \boxed{\displaystyle
                 v \ \le\ C\exp(C k^{600})\,n
                        \left(\frac{1+z+s\ln^2(2n)}n\right)^{\delta^3\theta}
                                  \ln^{\delta^2\theta}(2n).}      \tag{1}
\]
We keep slack in the logarithms. In particular when \(v\ge c n\) and \(s+z\le n^{1-\epsilon}\) for fixed positive \(c,\epsilon\),
\[
                             k\gtrsim_{c,\epsilon}(\ln n)^{1/600}.
\]
Neither the amount lost at a single high-degree vertex of S nor the number of initially exposed bivalents is used as a bound on z.

## 2. The two different packings

Take J as in [PowerBlockers §2](PowerBlockers.md#2-one-simultaneous-packing). Its role is to exclude two missing incidences at a site and paths at distances \(2^j-2\) between different exposed sites **outside J**. Use one maximal choice, valid simultaneously over all exponents. As there,
\[
                         |J|\ll n((1+s\ln(2n))/n)^\delta.
\]
Now take a maximal family of powered paths (including price two) between one site of J and one site of S, with nonempty interiors in \(V(Y)-J\), using the edges of Y except for the last incidence to S. Require pairwise disjoint **open parts** only. Call the union of these open parts B.

At a fixed price \(2^j\), two such paths with the same ends give a genuine dyadic cycle, and a dyadic cycle of the simple projection on \(J\cup S\) lifts to one at the common multiplier. To invoke the 2-degeneracy projection rule, it suffices that the order of the projection be below n. If \(J\cup S\) is the whole order there are no eligible paths. Thus at most \(2(|J|+s)\) paths are chosen at any price. By the disjoint path bound in H,
\[
                 |B|\ll n\left(\frac{1+(|J|+s)\ln(2n)}n\right)^\delta.
\]
Any powered path of this type must meet B on its open part. This conclusion charges the distinct J sites anew but not each of their incidences. In particular a path of length \(2^j-1\) in Y from a site of J to an S neighbor, avoiding J after departure and avoiding B after departure, is impossible. Append its actual final incidence to S.

## 3. Only the first set blocks

Choose the completed skeleton K in Y as in PowerBlockers §3, including J, B and every former exception. The fan and disjoint path bounds give
\[
             |K|\ll n ((1+z+|J|+|B|)/n)^\delta .
\]
Work on the same consecutive-label test F of PowerBlockers §4. Its order plus one is strictly below n. Its only potential interior exceptions are the at most \(2k^2\) paid third-label coordinates. Every other internal bivalent sees an actual S site. In fact it lost exactly one incidence to S, since no site off J can have two.

Block precisely those of the two poles which belong to J. A path in F avoiding these poles is disjoint from J, so the shifted-distance test holds by the first packing. A path starting at a blocked pole and then staying strictly inside F misses **both** J and B after departure. If it ends at a nonexceptional internal bivalent it cannot have length \(2^j-1\) for \(j\ge1\), by the second packing. All edges of F are actual Y edges. This proves both guards, including when one pole is in \(B-J\): that pole is free in the first test and cannot be an internal site of any second test.

Consequently [PolynomialMarked](PolynomialMarked.md) gives, at every such consecutive pair,
\[
                 M\le 10^{400}k^{300}(2k^2+1)^{150}
                                      \le 10^{400}3^{150} k^{600}.
\]
Apply the all-pairs-through-sites payment of PowerBlockers §5 at precisely this M, using all actual names in \(S\cup V(K)\). The order cost per exterior name is at most \(100(M+2)4^{4M+6}\). This proves (1) by substitution. For example write \(a=(1+z+s\ln^2(2n))/n\). When \(a\le1\), the three order fractions \(|J|/n,|B|/n,|K|/n\) are respectively at most constants times \(a^\delta,a^{\delta^2}\ln^\delta(2n),a^{\delta^3}\ln^{\delta^2}(2n)\). The other case is immediate from \(v\le n\).

## 4. Limit of the application

The exponential estimate of PowerBlockers remains independently available without the added pole-price comparisons. The small-power improvement here still concerns distinct path lengths. It does not make a sumset into an interval. The attachment count in §6 of that note also remains necessary whenever the number of prices on a linear side is \(o((\ln n)^{1/600})\). A large number of joints whose discarded branches reach different exterior sites cannot be charged as direct edges by either packing.
