# Polynomial terminal width unless one site sees many cubic neighbors

2 January 2027 UTC. The additive loss in [the deletion distance](radial_distance_damage.md) lets us repair a connected part of a skeleton at a cost quadratic in a **local number of actual cubic neighbors**. No order upper bound by a specific low power of the price is used, and no initial bound on the diameter of the price path is needed.

## 1. The result

Use a growing 2-connected simple dyadic-free graph X of order \(n\le2N\), bounded original low count and strict one-defect comparison. Take a connected nonempty open set U with precisely two exterior vertices x,y and full stars at its open sites, with \(|U|+2<N\) and a true exterior bypass. Use its genuine proper prices without a direct x,y edge. Require all the inputs of [the affordable rigid proof](radial_affordable_rigid.md#1-statement), [geodesic marking](radial_geodesic_marks.md#2-a-geodesic-collects-marks), [the low-site width obstruction](radial_width_damage.md) and the [additive distance estimate](radial_distance_damage.md#1-result). Fixed power choices made sufficiently small at their applications suffice.

Take \(D\ge n^a\) at fixed \(a>0\) up to the true maximum of this opening. Put
\[
                   L=\max_{v\in U}
                         |\{w\in N_X(v)\cap U:\deg_X(w)=3\}|.
\]
For every fixed \(0\le\lambda<1/2\), there is a positive \(\kappa=\kappa(a,\lambda)\) such that, eventually,
\[
       \boxed{ L\le D^\lambda
                    \quad\Longrightarrow\quad
               \mathcal L(U)\cap[1,D]\text{ contains an integer
                      interval of width at least }D^\kappa .}   \tag{1}
\]
It is sufficient to bound maximum degree by the same quantity. The actual test allows arbitrarily many incidences to other vertices of degree at least four.

Consequently if the largest such width is \(D^{o(1)}\), some true site in U has \(D^{1/2-o(1)}\) or more different cubic neighbors in U. The site and neighbors are inside the price test, even when one outside label has huge degree. Different disjoint open tests pay for different such sites and neighbors.

Here are sufficient parameter choices. Take \(\epsilon=1/8\), \(J=\lceil5/a\rceil+2\) and
\[
            0<\kappa<\min\left\{\frac{\epsilon}{8(J+1)},\
                                        \frac{1-2\lambda}{2}\right\}.
                                                               \tag{2}
\]
Take \(k=\lceil D^\kappa\rceil\). Write subpower errors \(D^{o(1)}\) for using successively smaller fixed power inputs in their uniform ranges. These can all be taken below any assigned positive power loss by a fixed choice before passing to large order. Use \(s=D^{o(1)}\) with \(\tau_s(X)=0\). Under the [quantitative thresholds](expander_forward_spacing.md#5-a-quantitative-consequence) one can use their subpower bounds instead.

## 2. A cheap rigid opening at this larger k

Suppose the interval in (1) fails. Repeat [the rigid descent §§2–5](radial_affordable_rigid.md#2-two-cheap-prices-on-every-genuine-ordinary-piece) with these choices. We check the k dependence instead of invoking its subpower statement. There is a common cheap unit price bound \(R=O(s\ln(2n))\) using the same fixed local alternative at a constant number of changes. It does not depend on the present k.

At \(Q=\lfloor D^{1-\epsilon}\rfloor\) the descent prices through the fixed number J of levels satisfy
\[
           L_j=D^{1-\epsilon/2-2j\kappa+o(1)},\qquad
                         k(Q+2)R=o(L_j).
\]
Indeed \((2J+1)\kappa<\epsilon/2\). The frozen costs still total \(o(D)\). The excess charges for k disjoint leaves, k unary rigid advances and the opposite-branch series comparison all fit below D as before.

If every visited rigid circumference is below Q at a call, the long plain run has length \(l\gtrsim L_j/k\). In particular \(l/20\ge n^{a/3}\) for large n, and \(l/k\to\infty\). The aligned result still supplies a next true block of maximum at least \(l/(256k)\ge L_{j+1}\) and with order down by the factor \(l/20\). Thus J transitions are impossible. At the retained rigid occurrence we have the same 3-connected T with marker e, projected short rank zero and logical terminal path P of m edges, where
\[
                   Q/200\le m\le Q,\qquad V=\lfloor D/(4R)\rfloor .
\]
Mark nonbare links other than e. Every simple terminal path with at most V logical edges uses fewer than k marks. Its cheap choices would otherwise give the prohibited interval. These statements concern logical length and permit links with maximum above D.

Close this actual occurrence by one cheapest genuine exterior bypass, forming the physical host G of [the localized calculation](radial_geodesic_marks.md#5-the-price-is-paid-inside-the-occurrence). It costs at most s outside the occurrence. Use least actual weights on all logical links including the bypass. Weighted distances after deleting any logical vertices equal distances in the physical deletion by [the projection argument](radial_private_bypass.md#1-the-cost-at-compact-parts). The occurrence has full stars at nonpoles and is bivalent at its poles inside the body. Thus G has \(O(s+1)\) low sites and each G site has at most \(L+O(s+1)\) cubic neighbors in G. Only its two poles and the bypass can change the original count on the interior, and the poles themselves now have degree three. In particular no exterior star of X is included in L by this step.

For **any** q sites removed in G, the low count in the remaining graph is at most
\[
              O\big(s+1+q(L+s+1)+q^2\big).                     \tag{3}
\]
Each newly low vertex formerly of degree at least four requires two different removed neighbors. No two vertices can use the same pair by square exclusion. This is the sole degree count in the proof.

## 3. A direct small repair

Suppose F is a connected subgraph of T with at least four sites and at most Z logical edges. Among its surviving sites after deleting any one or two T vertices, weighted distances are at most
\[
                       H=C(s Z+L+s+E+1),
\]
where \(E=D^{o(1)}\) pays the [additive metric test](radial_distance_damage.md#1-result). Indeed the original G distances are at most \(sZ\), the required sites remain connected by 3-connectivity and physical lifting, and the low count after either deletion obeys (3) with \(q\le2\). Each weighted path through H costs at most H logical edges.

One can build J' containing F in T, with at most \(O(Z H^2)\) edges, such that all surviving F sites are mutually connected after deleting any two sites anywhere. Here are the counts, with all the new routes used for connectivity only.

* For each pair of F sites a,b to be deleted, join the components of \(F-\{a,b\}\) to one another by paths of cost at most H avoiding the pair. It suffices to take a star on those components with one representative each. Their count is at most \(1+\deg_F(a)+\deg_F(b)\), and the total count of requests is \(O(Z^2)\).
* For each one F site a to be deleted, join the components of \(F-a\) likewise by a star of paths avoiding a. The total request count is \(O(Z)\). For each new path and each of its internal sites b outside F, also take one path between the same two ends avoiding both a and b, again of cost at most H.

When one loss is in F and the other is outside, each link of the second star still works, by using its own backup only if necessary. If no site of F is lost it already suffices. Thus the total
\[
                          O(Z^2 H+ZH^2)=O(ZH^2)
\]
proves the claim without needing J' to be induced.

## 4. Both diameter possibilities

Take the S of order \(O(s^2\ln(2n))\) used as L in [the geodesic mark construction](radial_geodesic_marks.md#2-a-geodesic-collects-marks). If any P site is at weighted T distance at least \(100(k+1)S\) from any T vertex, that argument gives a connected F with at most \(Z=\lceil201(k+1)S\rceil\) edges containing a simple path with \(6k\) marks and a P edge. Its windows, size bound and fixed embedded-loss inputs work for this k whenever the stated length is available. Thus
\[
             Z=D^{\kappa+o(1)},\qquad
             |E(J')|\le D^{\kappa+2\max(\lambda,\kappa)+o(1)}
                           =o(V)
\]
by (2), increasing the upper-bound constant as needed. This contradicts [the marked torso and two approaches](radial_geodesic_marks.md#3-a-compact-connected-part-that-cannot-be-repaired). That extraction needs just the logical edge count of J'. Its cycle through the recovered marks can keep the two P flanks or can reach them via two disjoint approaches lifted with the cycle. It would give a simple terminal path through V with at least k marks.

Consequently all P sites have G diameter \(D^{\kappa+o(1)}\) or less. Lift P at its true minima, of total price w with \(m\le w\le m+k s\). This lift still has diameter \(d\le D^{\kappa+o(1)}\). Every proper replacement through \(2w\) inside the occurrence extends below D on the original test U, since \(w=o(D)\) and the original outside charge is \(o(D)\). Use the whole open interior of the occurrence, excluding the two poles and the bypass, with its true exterior labels in G. Only internal edges and edges from an internal site to one of the poles are permitted for this proper test. The lifted path has a nonempty open part.

Apply [the low-count version](radial_width_damage.md#7-saving-one-factor-of-r-for-the-low-count-alone) on G at the lift, with \(t=k\) and short wave threshold \(r=D^{o(1)}\). The restored-block rank estimate there is permitted at a sufficiently small fixed power of n, or at the quantitative input. All powers can be chosen below the margins in (2). The shortness condition holds since
\[
                       k^3dr\le D^{4\kappa+o(1)}=o(w).
\]
Failure of the unit interval gives a set of \(q\le D^{4\kappa+o(1)}\) sites in G whose deletion leaves at least a fixed positive multiple of w sites low. By (3) that low count is
\[
            O\big(D^{\max(4\kappa+\lambda,\,8\kappa)+o(1)}\big)
                                   =o(w),
\]
since the exponent is below \(1-\epsilon\) in (2). This proves (1).

The proof gives an alternative in the unrestricted case. The high cubic-neighbor count is a real physical charge, but a star supplying it is not excluded by this theorem. No upper bound on the order of a counterexample follows here.

## 5. High-degree sites near the whole exposed route

There is also a location version under the original denial of width \(k=D^{o(1)}\). In the same chosen rigid occurrence **every** site of P has a site of U with \(D^{1/2-o(1)}\) cubic neighbors in U within G distance \(D^{o(1)}\). When the diameter is small use (3) on the deletion in §4, whose sites all lie on short ears of the physical lift. Now the deletion size and the G diameter of that lift are subpower. The number of losses is at least \(D^{1-\epsilon-o(1)}\) while at most \(D^{o(1)}\) vertices can lose two different neighbors there. Thus a single member of this deletion sees at least \(D^{1-\epsilon-o(1)}\) old cubic neighbors. It is a true interior site since the bypass and both poles have bounded degree.

Otherwise apply the compact argument separately at each P site which has a sufficiently distant mate. The old sites lie within \(D^{o(1)}\) of that position. The only additional possible deletion sites b in §3 are on one of the first shortest paths after removing a single old site. Choose these first paths at true weighted distance. By [the compact height test](radial_moving_hubs.md#2-each-geodesic-stays-near-its-own-original-subgraph) they all remain within \(D^{o(1)}\) of the old sites, since their minimum lifts are geodesics after the respective deletion and the connected lifted F has subpower diameter. The protected input at this scale applies in G with \(O(s+1)\) lows. Thus only cubic-neighbor counts in this neighborhood were used. At subpower k, any fixed loss below exponent \(1/2\) there would again give a successful small repair, impossible. A position without a distant mate already gives the small-diameter case for the entire P.

[The finite tests](radial_degree_width_check.py) and [receipt](radial_degree_width_check.txt) cover the local repairs, both kinds of deletion, actual cubic-neighbor accounting on square-free graphs, and the exponent margins in exact rational arithmetic.

## 6. A distributional version

Write \(L_v\) for the cubic-neighbor count in §1 before maximizing over v. For any fixed \(0<\xi<1/4\), the weaker hypothesis
\[
               \sum_{v\in U:\ L_v\ge D^{1/2-\xi}} L_v
                                          \le D^{1-\xi}         \tag{4}
\]
still forces a polynomial width through D. Thus under a denial of subpower width the sum of the high counts exceeds \(D^{1-\xi}\) for **every** such fixed \(\xi\). For instance \(\sum_{v\in U}L_v^2\ge D^{3/2-o(1)}\) under that denial.

Here use \(\epsilon=\xi/4\) and \(0<\kappa<\min(\epsilon/(8(J+1)),\xi/20)\) in the same argument, with \(\lambda=1/2-\xi/4\). In §5 one may take a neighborhood of G radius \(D^{\kappa+o(1)}\) at the polynomial k now used. Indeed the lifted connected support has that diameter bound and the compact height proof is linear in that diameter plus the protected scale. If the P diameter is above \(200(k+1)S\), every P position has a distant mate and therefore sees, in that neighborhood, a site with \(L_v>D^\lambda\). Otherwise the P diameter already costs \(D^{\kappa+o(1)}\).

In the former case the number of such sites is at most \(D^{1/2-3\xi/4}\) under (4). Covering P by their balls and following its successive steps at cost at most s gives
\[
                    d\le D^{1/2-3\xi/4+\kappa+o(1)}
\]
for the diameter of the lifted P as well. Indeed the centers of balls containing consecutive sites have distance at most twice the radius plus s. A simple chain in this graph of centers uses at most their number. The same bound holds in the earlier small-diameter case.

The width obstruction now requires \(q\le D^{1/2-3\xi/4+4\kappa+o(1)}\) sites making \(\Omega(D^{1-\epsilon})\) positions low. Pay (4) once for high cubic-neighbor counts, at most \(q D^\lambda\) for other cubic-neighbor counts, plus \(O(q^2+(q+1)(s+1))\) as in (3). The two relevant exponents are
\[
             1-\xi+4\kappa,\qquad 1-3\xi/2+8\kappa,
\]
both strictly below \(1-\epsilon\). This proves (4) suffices. In summing this restriction over genuine two-contact openings with disjoint open sets the same site need not be counted twice. The threshold does not assert that these cubic-neighbor counts are available elsewhere in X, outside the tested open regions.
