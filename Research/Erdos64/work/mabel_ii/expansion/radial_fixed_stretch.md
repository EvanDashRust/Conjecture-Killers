# A fractional cut for all fixed stretches across a whole level gap

2 January 2027 UTC. This extends [the near-geodesic weights](expander_near_routes.md) to **any fixed stretch**, and to a whole pair of terminal sets in the original graph. The price of an excursion need not be close to its progress, and its hits on a prescribed route need not respect height order. The additional inputs are [the packed level-width profile](radial_thin_packing.md#5-width-over-many-levels-and-many-roots) and the finite two-scale calculation below.

## 1. Statement

Take X simple, 2-connected and dyadic-free on \(n\le2N\) vertices, z original sites below degree three and the numerical comparison strict below N. Use the [aggregate interval estimate](aggregate_intervals.md#1-statement-with-a-reusable-input) at exponent \(Q=1+p\) with \(p>1\), including its required slope and other hypotheses. Under [the difference-count extension](price_difference_seed.md#3-iteration-consequence), any fixed \(1<p<2\) is available. Write
\[
             B(r)=(1+z)\ln(2r)+n r^{-p}\mathcal L_r^E ,
\]
with E a sufficiently large fixed exponent and \(\mathcal L_r=\ln(2r)\) or \(\ln(2n)\) according to the local or global version. The local version of the iteration requires \(z\le\sqrt n\) and its additional partition input.

Fix any root o, writing f for physical distance from o. Fix \(i\ge0\), an integer \(d\ge1\), and a component D on levels at least \(i+d\). Let P be any geodesic from o to a site of D at level \(i+d\), which exists by shortest ascent. Take **any fixed** \(C\ge1\). There is \(c_C>0\) such that at all sufficiently large integer r,
\[
                      r+B(r)\le c_C d                             \tag{1}
\]
implies the following. There are nonnegative weights w supported at distance at most r of the central half of \(P[i,i+d]\), wholly at levels strictly between i and \(i+d\), satisfying
\[
 \boxed{\displaystyle
       \sum_{v\in X}w(v)\ll_C r,\qquad
       \sum_{v\in W} w(v)\ge1
       \quad\text{for every simple }W:\{f\le i\}\longrightarrow D
                         \text{ of cost at most }Cd .}                 \tag{2}
\]
One common assignment works for all these paths. The implicit constants can depend on the fixed interval and profile inputs. The proof also specifies how their losses combine at multiple disjoint gaps. Paths can be reversed and walks shortened by erasing loops. The weights do not purport to be an integral hitting set.

At \(i=0\) this applies to any fixed pair at distance d. For instance at \(z=O(1)\), \(d\gtrsim n^b\) and \(b>1/Q\), any fixed
\[
                      (1-b)/p<\rho<b
\]
admits \(r=\lceil n^\rho\rceil=o(d)\). Every fixed stretch C is allowed with this **same power**, as n grows. The upper bound is on the total mass of any fractional packing with unit site capacity at ordinary internal positions of these routes.

## 2. A finite time-and-height calculation

Fix \(K\ge1\). Define
\[
   H=10^6\lceil\log_2(2K)\rceil,\qquad J=\lceil10KH\rceil,\qquad
               \kappa=1/(H^2 2^J),\qquad A=10^6/\kappa .
\]
Let \(l\ge Ar\) be an integer, \(r\ge1\). On a time interval \([0,M]\), \(M\le Kl\), take any 1-Lipschitz function F. Assume at least \(l/2\) different integer labels t have records consisting of an integer time \(s_t\in[0,M]\), a position \(a_t\) and a connector cost \(h_t\) with
\[
              |F(s_t)-t|\le r,\quad |a_t-t|\le r,\quad 0\le h_t\le r .
\]
No monotonicity of the assigned times is required.

There are records j,k with \(L=|a_j-a_k|\ge\kappa l\), \(|j-k|>2r\), and a power of two P such that
\[
  \boxed{\displaystyle
       0.4L\le P-\big(L+|s_j-s_k|+h_j+h_k\big)\le0.6L.}              \tag{3}
\]
Thus only the interval of positions needs to pay the remaining price.

Suppose not. Take any nonempty consecutive list in **time** order keeping all ties at one time together. Write N for the number of records in this list, I for the closed interval between its extreme times, T for its length and g for the largest gap between successive times, zero at a singleton. Put \(u=g+r+\kappa l\).

**Dyadic shifts.** For every dyadic P and every \(x,x+P\in I\),
\[
                               |F(x+P)-F(x)|\le250u .
\]
Indeed interpolate continuously to a time \(s\in[x,x+P]\) with \(s-x+1.5|F(s)-F(x)|=P\). Such a time exists by the endpoint values. Put \(b=|F(s)-F(x)|\). Choose records with times within g of x and s, respectively. If \(b\ge100u\), their positions have difference L within \(2g+4r\) of b, so \(L\ge96u\) and the two distinct integer labels differ by at least \(L-2r>2r\). But
\[
  \left|P-\big(1.5L+|s_j-s_k|+h_j+h_k\big)\right|
                            \le5g+8r\le8u<0.1L ,
\]
which gives (3). Therefore \(b<100u\). The remaining time \(x+P-s\) is \(1.5b\). Lipschitz continuity proves the shift bound. In this application a power of one or two would be too small to give \(b\ge100u\).

**Largest gap.** To compare any two times of I, expand their difference in binary, using only dyadic steps at least u and omitting a final remainder below \(2u\). There are at most \(2\log_2(2+T/u)\) such steps. The shift bound and the height error r at the records therefore give
\[
                         N\le 1000u\log_2(2+T/u).                       \tag{4}
\]
Indeed the labels are different integers in an interval bounded by the variation of F plus \(2r\). If \(T\le10KN\) then \(u\ge N/H\). Otherwise monotonicity of \(u\log_2(2+T/u)\) and
\(1000\log_2(2+10KH)<H\) would contradict (4). At
\(N\ge2H(r+\kappa l)\) this forces \(g\ge N/(2H)\).

**Disjoint payments.** Begin with all records sorted by time. At each of J rounds split each list meeting these last two inequalities on T,N at one of its largest gaps. The gap is positive, so ties stay together. Carry all other lists unchanged. At any round the lengths of the current intervals sum to at most M. Thus lists with \(T>10KN\) account for at most \(l/10\) records. The small lists account for at most
\[
                  2^J\,2H(r+\kappa l)\le4l/H<l/10 .
\]
So each round splits lists with at least \(3l/10\) records, removing at least \(3l/(20H)\) total length in gaps. All these open gaps are disjoint across **all** rounds. The total would exceed \(Kl\), impossible. This proves (3).

## 3. Fixing the choices before seeing the route

Let \(\Gamma\) be the integer levels from \(i+\lceil d/4\rceil\) to \(i+\lfloor3d/4\rfloor\). Use consecutive r-edge windows on that portion of P, leaving fewer than r steps at the end. For each use [the protected interval test](radial_thin_packing.md#2-one-type-of-failure-is-entirely-local). At most \(O(B(r)/r)\) windows fail by alternating colors. On every successful window fix in advance one true simple replacement per increment
\[
                         \lceil r/20\rceil,\ldots,r .
\]
These exist at sufficiently small fixed starting tolerance. The two open-ball restriction implies the replacements in different windows are independent, by the original geodesic distances.

Give each P site at a level of \(\Gamma\) weight one. Add \(1/r\) to each internal site of each of the chosen replacements, allowing repeated charges. These preliminary weights \(w_0\) have total \(O(d)\), since each of at most \(d/r\) windows has at most r chosen replacements, each using at most \(2r\) interior sites. All charged sites lie within distance r of this P portion.

Take any path W as in (2), in the indicated direction, and suppose
\[
                            w_0(W)<c d/r                              \tag{4}
\]
for a sufficiently small constant c. Make a window unusable if it failed or more than \(r/20\) of its prescribed alternatives have an open site on W. Then
\[
          r\cdot\#\{\text{unusable windows}\}\le O(B(r))+20cd .        \tag{5}
\]
In every other window the zero increment and at least \(0.89r\) distinct positive increments at most r remain for large r. All the chosen nonzero increments avoid W internally.

## 4. Last visits to the intermediate levels

For each \(t\in\Gamma\) let \(v_t\) be the **last** W site at level t. These visits occur in strictly increasing order, since f changes by at most one per edge and W ends above every considered level. The entire suffix from \(v_t\) stays at levels at least t, as does the corresponding P suffix. Their respective endpoints are connected in D. Thus \(v_t\) and \(P_t\) are in the same high component at t. By [the width profile](radial_thin_packing.md#5-width-over-many-levels-and-many-roots), all but \(O(B(r))\) levels in \(\Gamma\) satisfy
\[
                              d_X(P_t,v_t)\le r .                       \tag{6}
\]
Use the profile at \(\lfloor r/3\rfloor\) and E large enough. This estimate does not multiply the cost by the number of possible W.

Split W at all its visits to the P sites of \(\Gamma\). This gives at most \(1+cd/r\) portions by (4). Assign each \(v_t\) at a joint to the earlier of its two portions. By order, each nonempty list of assigned levels is a consecutive interval of integers. For a portion write l for the number of its assigned levels and M for its length in edges.

Use the constants in §2 at \(K=20C\). Some portion satisfies all the following.

* \(l\ge Ar\) and \(M\le Kl\).
* At most \(l/10\) of its levels fail (6).
* The number of P edges with both coordinates in its level interval and lying inside unusable windows is at most \(\kappa l/100\).

Indeed the total number of assigned levels is at least \(d/2-1\). Short lists cost at most \(A(r+cd)\), long walks with \(M>Kl\) cost at most \(Cd/K\) levels, and poor coverage in (6) costs \(O(B(r))\). The last failures cost at most \(100\{O(B(r))+20cd\}/\kappa\) levels by (5). We count **edges** of each unusable window lying in the level interval, so a window straddling two lists cannot cause a double charge. Choose c sufficiently small after K and its constants, then \(c_C\) in (1) sufficiently small. The total lost is below \(d/2-1\).

Write Q for this chosen portion of W. Its open part misses the whole P segment indexed by \(\Gamma\). Count t only in the middle three quarters of the assigned interval, discarding the first and last \(\lceil l/8\rceil\) indices. Discard failures of (6) and indices within r of the level of either end of Q, at most \(l/10+4r+2\) more. There remain at least \(l/2\) distinct t.

For each remaining t take a shortest connection from \(P_t\) to \(v_t\). Trim at its first Q site, then its last P site before that hit. The connecting price \(h_t\) is at most r. Its Q end is internal by the exclusion near the two end levels. Because Q has no internal contact with the P segment on \(\Gamma\), and t is at least r steps inside that segment, this is a connection between different sites. Its open interior avoids both P and Q. Denote the Q end's position along Q by \(s_t\), and the P end's coordinate by \(a_t\). Then
\[
                     |f(Q_{s_t})-t|\le r,\qquad |a_t-t|\le r .
\]
All sites on this connector lie within distance r of \(P_t\). Times \(s_t\) can be quite different from the times of the original last visits. No order assumption about the trimmed times enters §2.

## 5. Closing one genuine cycle

Apply §2 with F the linear interpolation of f on Q, which is 1-Lipschitz. Its two selected connectors are disjoint since \(|j-k|>2r\) on the original geodesic. The interval between the two P contacts lies in the assigned interval, and its length L satisfies
\[
                    L\ge\kappa l\ge\kappa Ar\ge10^4r .
\]
The Q portion between the selected times has no P visit on the chosen P interval, since both times are internal on Q. Thus the two connectors, this Q portion and the P interval give one simple cycle, regardless of the order of the Q contacts. By (3) an increase between \(0.4L\) and \(0.6L\) would give a power of two.

On this P interval use only whole usable windows staying at least \(3r\) from either end in P coordinates. Their total length is at least \(L-8r-\kappa l/100\ge0.95 L\). Choices on them are independent off the geodesic. Their interiors avoid Q by the selection in §3, and avoid both connectors since every connector site is within r of its actual P contact. The original zero increment also avoids the fixed pieces except for the required successive joins.

Each increment set contains zero and at least \(0.89r\) different members in \([1,r]\), giving gcd one. Their total width is at least \(0.89\cdot0.95 L\). By [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) the loss of the resulting integer interval at either end is at most \(12r/0.89<14r\). This more than covers the requested increment of (3). We obtain the power on that **same simple physical cycle**, a contradiction. Thus (4) is impossible. Taking \(w=r w_0/(cd)\) proves (2).

[Finite controls](radial_stretch_check.py) and [receipt](radial_stretch_check.txt) cover 65,812 exact cube subsets, 7,000 induction and 5,994 dyadic rounding inequalities, 16,857 trimmed contacts, 1,044 simple connector cycles and the additive-slack state graphs. Run `python -B radial_stretch_check.py` with NetworkX. These are controls on the finite interfaces, without assuming the fixtures are minima.
