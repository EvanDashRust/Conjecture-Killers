# A strict gain through both open balls at the seed scale

2 January 2027 UTC. The [guarded midpoint theorem](expander_sphere_middle.md) reaches every factor below two. A **balanced distance coordinate** and a local version of the [sphere crossing test](sphere_crossing.md) give a strict margin at the very same scale. We use the [additional multiplicative comparison](../../astra63/weighted_damage.md#physical-conclusion) on physical open sets with their actual labels. We do not need a bound on the ambient diameter of level parts here.

## 1. Statement

Take X, \(n\le2N\), z, \(q,\ T(n)\), a connected induced J with poles u,v, intrinsic distance d, and the missing-star guard (1) of [the midpoint theorem](expander_sphere_middle.md#1-statement-and-the-inductive-guard). Suppose \(2<\lambda\le5/2\) in the multiplicative comparison. Write \(\omega=\lambda-2>0\). For each fixed \(0<\epsilon<1/4\) there is \(C_{\epsilon,\omega}<\infty\) such that for \(d\ge C_{\epsilon,\omega}(z+T(n))\) the actual simple u,v prices in J include
\[
                  \boxed{[(1+\epsilon)d,\,
                           (2+\omega/10^5)d]_{\mathbb Z}.}      \tag{1}
\]
In X itself these prices are attainable with all open sites inside **both** open d-balls, by taking J to be the component on an original geodesic in precisely that restriction with its terminals restored. The same assertion applies to subsegments of a longer geodesic with the unchanged remainder, by the [protected tiling argument](protected_interval.md#1-tiling-sections-whose-small-balls-stay-inside). The price coefficient here is smaller than the full slope available at the separate [thin-layer scale](two_sphere_interval.md).

## 2. A crossing localized to an original geodesic site

Use intrinsic J distances f from u and g from v and the 1-Lipschitz function
\[
                               h=(f-g+d)/2 .
\]
It takes integer or half-integer values, and on an original J-geodesic P it equals the coordinate from u. Put \(m=\lfloor d/1000\rfloor\). At one of the three choices
\[
             i=\lfloor d/2\rfloor+4jm,\quad j=0,1,2,\qquad
                              l=d-m-i ,
\]
we will have a crossing from \(A=\{h\le i\}\) to \(B=\{h\ge i+m\}\) of price p with
\[
             (2+3\omega/4)m\le p\le20m ,                       \tag{2}
\]
whose whole support is within J-distance \(20m\) of \(P_i\). Its open interior is entirely in the component W of \(i<h<i+m\) containing the indicated open m-step section of P. We use the actual labels in A,B adjacent to W. Every proper crossing has length at least m by the coordinate h, with equality on P.

Suppose the indicated crossing does not occur in this neighborhood. Take
\(a=\lceil (2+3\omega/4)m\rceil-1<2.5m\).
As in [the low-union proof](sphere_crossing.md#2-the-low-crossing-component), take the union of the paths of price at most a and keep the component Z of their **open parts** containing the original open m-step section. Include only their actual incident edges at the outside labels. Denote this physical graph by F. Let \(p_*=P_{i+1}\), an ordinary site in Z.

**Localization.** All of Z is within intrinsic Z-distance \(8m\) of \(p_*\). Otherwise take a Z site at distance exactly \(8m\) and one of its witnessing low paths. The open parts of this path and the original P crossing are disjoint since their lengths sum to less than \(8m\). A shortest connector in Z between the open parts costs at most \(8m\) and at least \(8m-m-a\), and meets the open parts only at its ends. Take the original path from A to its connector end, the connector, and the second path on to B. The route is a single proper crossing since its open sites are all inside Z and its two labels differ. The price is above \(a\) and below \(12m\). It stays within the stated neighborhood by the choice of connector and the distances of the two original open paths from \(p_*\). This contradicts failure. Thus the localization holds, and every F site lies within J-distance \(8m+2\) of \(P_i\).

Consequently all actual proper crossings in F have price at most a. Indeed fold A and B separately just for this assertion. If there were a least price above a, it would be greater than \(20m\) by localization. This is impossible by the [middle-of-a-high-path test](geodesic_rise.md#2-an-exact-union-of-cheap-paths), since every vertex occurs on some low crossing and \(20m>3a+2\).

At an open site of F missing an X incidence, the turn test at threshold m now works exactly as in [the crossing proof](sphere_crossing.md#2-the-low-crossing-component). All m-short cycles touching this site are in J: a first departure would require reaching an old lost star, while all points at J-distance at most \(10m\) from \(P_i\) have both f and g below \(d-1\). The relevant trace in W is an internal cycle or a passage ending in the true label sets. After the two separate folds, either a mixed turn gives an already short crossing or an exchange of price at most m on a witnessing low path. In either case a new proper crossing through the turn would have length at most \(a+m\) and would remain in the \(20m\)-neighborhood. Thus it would have to be low, contradicting the missing edge. The [selected incidence rank](geodesic_rise.md#3-testing-a-subset-of-the-incidence-rows) in **X** therefore charges at most \(2+2\tau_m(X)\) such sites.

If \(|Z|+2<N\), [the multiplicative crossing bound](../../astra63/weighted_damage.md#physical-conclusion) with weights zero and all proper prices bounded by n forces a price in F at least
\[
                      \lambda m-O(1+z+\tau_m(X)+\ln(2n))>a,
\]
impossible. The inequality holds at sufficiently large coefficient by exactly the rank comparison in [the midpoint proof §2](expander_sphere_middle.md#2-the-initial-interval-and-the-middle-crossing). The three possible exceptions of order at least \(N-2\) would lie in disjoint **h** bands. This is impossible since \(n\le2N\), at sufficiently large n. This proves (2).

## 3. Paying just the unavailable portions at one end

Fix the crossing, writing x for its A end and y for its B end. We have \(i-1\le h(x)\le i\) by the first edge and
\[
               i-1\le L=f(x)\le i+20m .
\]
The latter bound uses the localization. Choose a J-geodesic Q from u to x, writing \(Q_s\) for its position s. Along Q the functions \(h(Q_s)\) and
\[
                            \alpha(s)=s-h(Q_s)
\]
are both nondecreasing, since \(f(Q_s)=s\) and g is 1-Lipschitz. In particular Q lies in A. We have
\[
       \alpha(L)=L-h(x)\le20m+1,\qquad
                           g(Q_s)=d-s+2\alpha(s).                \tag{3}
\]

Put \(e=\lfloor\omega m/1000\rfloor\). Let \(s_0\) be the last coordinate with \(g(Q_s)\ge d-e\) and \(s_1\) the first with \(h(Q_s)\ge i-e\). Both exist at large d. By (3),
\[
                   s_0\le 2\alpha(s_0)+e,\qquad
                   L-s_1\le L-i-\alpha(s_1)+e .
\]
They are in the stated order since \(s_0\le40m+2+e\) and \(s_1\ge i-e\). Their sum of discarded lengths satisfies
\[
                   s_0+L-s_1
                    \ \le\ 2(L-i)+2e+1,                        \tag{4}
\]
since \(\alpha(s_0)\le\alpha(s_1)\le\alpha(L)\le L-i+1\). The nondecreasing slack ensures that a loss at the far end of Q does not pay again for the same drift.

## 4. The price interval on that side

The portion strictly between \(s_0,s_1\) has \(g<d-e,\ h<i-e\) and \(f\le i+20m\). Every X walk of length at most \(\lfloor e/4\rfloor\) from such a site remains in J and A for large d, by the first-departure test at a missing star and the Lipschitz bounds. Divide this portion into consecutive edge intervals of length \(w=\lfloor e/10\rfloor\), leaving a remainder of less than w steps. Keep all other steps fixed. All endpoints of the chosen intervals satisfy the displayed strict inequalities, by omitting the two edges to the boundary indices if needed.

Each interval is geodesic even in X, since any shorter path would remain in J. Apply [the two-open-ball theorem below factor two](expander_sphere_middle.md#1-statement-and-the-inductive-guard) to its ends in X with tolerance
\(\xi=\omega/10^6\). All thresholds are met since w is at least a fixed positive fraction of d after \(\omega\) is fixed. Its replacement lies in J and A, since all ball witnesses of length at most w stay there. Each modified open portion misses every other Q vertex, and the open portions are pairwise disjoint, by [the protected-interval argument](protected_interval.md#1-tiling-sections-whose-small-balls-stay-inside) applied with intrinsic Q distances in J. The argument uses strict inequalities at the two ends of the modified portion.

For t equal to the total replaced length and k the number of intervals, the resulting u,x prices therefore contain a consecutive interval with lower end at most \(L+\xi t+k\) and upper end at least \(L+(1-\xi)t-k\). We have \(k=O_\omega(1)\), \(L\le d\) and, by (4),
\[
                        t\ge2i-L-2e-w-3.
\]
In particular the upper end is at least \(2i-3e-\xi d-O_\omega(1)\). All paths lie in A, with no other restriction on their possible boundary-level visits. The identical argument with the reflected coordinate \(d-h\) from v supplies paths from v to y in B, with upper end at least \(2l-3e-\xi d-O_\omega(1)\). For the upper bound on their starting price use \(g(y)\le l+21m\), by the same localization around \(P_i\); this changes the bound \(20m+1\) in (3) to \(21m+1\) with no effect on (4).

## 5. Joining the two sides

Keep the crossing of (2) fixed and join the modified left and right segments. They use disjoint sets A,B. Only x and y meet the crossing, which otherwise uses W. Thus **all** choices of the two intervals give simple paths in J. Their integer prices contain an interval with upper end at least
\[
 \begin{aligned}
       2i+2l-6e-2\xi d-O_\omega(1)+p
           &\ge 2d+3\omega m/4-6e-2\xi d-O_\omega(1)\\
           &\ge (2+\omega/10^5)d .
 \end{aligned}
\]
Use \(m\ge d/2000\) at large d. The lower end is at most
\[
                 i+l+41m+2\xi d+20m+O_\omega(1)<1.2d .
\]
It overlaps the interval already obtained on J from the midpoint theorem with tolerance \(\epsilon\). This proves (1). For the initial closed-ball restriction, deleting everything except u,v and the intersection of the two open balls gives the indicated paths with both open-ball constraints at this **strict** slope.

One consequence is that [the fixed-incidence price test](protected_interval.md#2-a-prescribed-boundary-cut-with-arbitrary-multiplicities) works at \(C_\epsilon(z+T(n))\) without the layer-diameter term, using \(2+\omega/10^5\) in place of \(\lambda\). Only the lower threshold on interval size changes. The proof still fixes the original two physical boundary edges before choosing any of the prices.

## 6. Checks

Run `python -B expander_sphere_checks.py` with NetworkX. The [script](expander_sphere_checks.py) checks 575 two-hit trials including 384 middle children, 264 one-sided radius caps, 40,000 price rows, 3,700 balanced-coordinate bills and 252 connectors in an open low union. The tests include 371 failures of the untrimmed opposite-ball assertion. [Receipt](expander_sphere_checks.txt). The graphs test the geometry, independently of the dyadic and large-order inputs.
