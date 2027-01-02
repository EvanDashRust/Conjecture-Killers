# Additive metric errors with no logarithmic multiplier on damage

2 January 2027 UTC. We charge motion during geodesic bisection to actual separated cycles. A single long move may use a cycle much bigger than the move itself. In that case we take the larger charge and also allow a proportionately larger neighborhood. One disjoint subfamily controls **every** bisection at once.

## 1. A finite height statement

Take a finite simple connected graph X of order n without dyadic cycles. Fix \(0<\mu\le1/2,\ 0<\epsilon\le\mu/10\), and a single integer distance \(r\ge100/\mu\). Use the following budget F. On each X-geodesic section of length r test for all terminal prices from \((1+\epsilon)r\) through \((2+\mu)r\), realized by simple paths internally in both open X balls of radius r. Require that in every family with disjoint two-ball domains (intersection of the two balls plus restored ends), the number of failed tests times r is at most F. A test for bounded supporting paths with the same length endpoints is also sufficient.

Write \(h=\lceil\log_2(2n)\rceil\). For any geodesic Q between two sites and any other simple path P between them, every site of Q lies within X-distance
\[
                            O_\mu(rh+F)
\]
of P. For **each root** o, at most \(O_\mu(F)\) levels j have two sites at level j connected entirely at levels at least j but at X-distance greater than \(C_\mu rh\). Thus each part of [the level tree](radial_thin.md#4-layers-and-arbitrary-connected-pieces) has diameter \(O_\mu(rh+F)\) and the tree distances have this additive error, with a single F term.

## 2. A common covering by balls

At any site p on one side of any geodesic triangle let d be its distance to the other two sides. For \(d>A r\) with \(A=10^5/\mu\), follow [the trimming construction](radial_thin.md#3-trimming-an-arbitrary-triangle) at connector limit \(4r\). This produces a **simple physical cycle** of length \(l\ge 2(d-4r)\), containing p, with at most three geodesic pieces and at most three connectors. By [the separated windows argument](radial_thin.md#2-a-direct-cycle-obstruction) full r-windows covering all but at most \(200r\) edges can be selected. They meet neither the other pieces nor their choices on open sites, and on one piece consecutive choices are compatible by geodesicity and the two open balls. One may keep every failed window unchanged.

If f denotes total failed length among them, the sum interval on that cycle has upper endpoint minus twice lower endpoint at least
\[
              \frac{\mu}{2}(l-200r-f)-200r-f .
\]
A nonnegative value is impossible by dyadic exclusion. Hence \(f\ge\mu l/10\). At least a sixth of this failed length can be taken with disjoint two-ball domains. Use one of the three pieces and the better of two alternating classes on it. These domains all lie in \(B_{2l}(p)\).

Collect one such ball of radius \(2l\) for every large move \((p,d)\), including all choices of triangles. Greedily keep disjoint balls in order of nonincreasing radius, breaking ties arbitrarily. Write their centers and radii as \(x_i,\rho_i\). From the tests within the retained balls,
\[
                          \sum_i\rho_i\le120F/\mu.               \tag{1}
\]
Each original large move from p to a nearest site on the other sides has both ends in one \(B_{3\rho_i}(x_i)\), since its original ball meets the selected one of at least its radius. This fact is simultaneous and does not require bisection paths to have disjoint triangles.

## 3. Motion in a bisection

Bisect P by edges, using geodesics from the two ends to its midpoint, and move the current site of Q to the nearer of those two sides by the above rule. Keep that side and the corresponding half of P. After at most h steps a site on P is reached. A move costs at most Ar or its two ends are covered together as in §2. For every initial segment of the sequence its net displacement is at most
\[
                      Arh+6\sum_{i\in I}\rho_i                  \tag{2}
\]
where I is the set of selected indices used on that segment. Indeed follow the sequence, jumping at the first large step using i directly to the end of the last such step in this segment, then continue. This uses each retained index at most once. With (1) this proves the geodesic assertion. Along just one initial segment one can require the balls \(B_{3\rho_i}(x_i)\) in (2) to touch the list of sites before moves in that segment.

For the level assertion put \(f=d_X(o,\cdot)\), \(R=\lceil10^3 Arh\rceil\). Suppose \(f(x)=f(y)=j\), \(d_X(x,y)>4R\), and a high path connects them at levels at least j. Take p on an ascent from x to o at distance R from x. Its distance to the high path is at least R. Every point on an ascent from y to o is also at distance at least R from p, since otherwise that point is less than \(2R\) steps up from y, contradicting \(d_X(x,y)>4R\).
Use the high path and the ascent from y as one path from x to o, erasing loops first. Apply the bisection with p on the geodesic from x to o and stop on first reaching X-distance at least \(R/2\) from p. Every large step before stopping, including the final step if large, starts within \(R/2\) of p. Thus for each exceptional j,
\[
                  \sum_{i:\ |f(x_i)-j|\le2R+3\rho_i}\rho_i
                                                    \ge R/20 .   \tag{3}
\]
Indices with \(\rho_i\ge R\) can affect at most \(O(\sum_i\rho_i)\) distinct integer levels in all, by counting their allowed intervals. For the remaining affected levels sum (3), using that each index with \(\rho_i<R\) contributes to \(O(R)\) levels. This again costs \(O(\sum_i\rho_i)\) levels. This proves the level count.

The maximum diameter statement follows either by applying the same bisection with R larger than the bound on all displacements, or by taking a level within \(O(F+1)\) steps toward the root that does not have an exception. The two ancestors there are connected at that level or higher. The usual projections of vertices to the part tree give the claimed additive metric approximation. The proof counts actual sites and uses no assumptions on their degrees.

## 4. Application to damage

For a 2-connected dyadic-free host of order \(n\le2N\) with z sites below degree three and the strict numerical one-defect comparison, [the rank iteration](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) applies with its stated inputs. In a two-ball test retain its component containing the section. New losses are at intrinsic distance at least \(r-1\) from one of the two ends. Thus the guarded aggregate test applies. At any fixed \(c>0\) we may take \(r=\lceil n^{c/2}\rceil\) with F of order \(O_c(1+z)\), choosing a fixed rank exponent \(Q>1+2/c\).
The choice also follows from the [unweighted-label route](restart_unweighted.md) with its separate inputs. On the stronger [forward-spacing hypotheses](expander_forward_spacing.md#5-a-quantitative-consequence) take \(r=\lceil\exp(C\ln^{3/4}(3n))\rceil\). Use (7) of [the quantitative iteration](restart_rate.md#4-fixed-amplification-depth) at its last exponent with the indicated reduced base thresholds. It too gives \(F=O(1+z)\). Neither application needs the physical low count to be bounded by a small power.

In particular the tree and bisection errors are \(O_c(z+n^c)\), or \(O(z+\exp(C'\ln^{3/4}(3n)))\) on the quantitative route. And **outside just \(O(1+z)\) levels** at any root, all parts have diameter \(O_c(n^c)\) or \(O(\exp(C'\ln^{3/4}(3n)))\), respectively. This last assertion separates radius from the number of exceptional levels. The latter sites on a single geodesic can be paid even if the total orders of the level parts are unbounded.

See [the finite controls](metric_damage_check.py) for the bisection cover and [the next argument](metric_separator.md) for the two-sided price calculation.
