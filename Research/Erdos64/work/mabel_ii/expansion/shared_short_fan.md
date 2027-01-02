# Minimum arm prices at a dense hub from the factor-two interval

2 January 2027 UTC. Use only the factor **two** version of [the two-sphere interval](two_sphere_interval.md#1-the-theorem), with its [physical-square diameter input](physical_squares.md#4-a-tree-of-thin-layers-at-every-root). Its *open* ball qualification allows a chain of terminal blocks, even when that chain has many bridges and is far from 2-connected. A second observation controls the possible dyadic phases at all station scales together.

## 1. Statement

Use a simple dyadic-free host of order \(m\le n\le2N\) under the numerical one-defect comparison. Take a rail of length at most m and a real hub z off it. At distinct positions \(i\in S\) suppose there are connected through graphs \(G_i\) with terminals i,z, each consisting of edges and sites on simple i,z paths. They meet the rail only at their own starts and are disjoint except for z. Let \(d_i\) be the minimum price from i to z and \(A_i\) the entire price menu in \(G_i\). Suppose
\[
                 |S|\ge c m,\qquad d_i\le C m,\qquad
                 \#\{\text{sites below degree three in }G_i\}\le U .
\]
No bound on a maximum through price is required. Under the cited inputs, for every fixed \(\rho>0\), all but at most \(\rho m\) stations satisfy
\[
 \boxed{\displaystyle
          d_i\ll_{C,c,\rho} 1+U+ (n/m)^{1/(2+s)},\qquad
          s=\delta(q-2)/4,\quad q=1+1/(1-\delta).}              \tag{1}
\]
The path exponent \(0<\delta\le1/4\) and its guarded inputs are those of the two-sphere theorem. No strict improvement beyond factor two is needed. The exponent uses the level-diameter term of that theorem as well as its seed.

## 2. A companion on the rail keeps the entire interval in one arm

Suppose \(i,j\) are distinct and \(d_j\ge d_i\). Make the real graph X out of \(G_i,G_j\) and their intervening rail segment of length t. It is 2-connected. Indeed deleting any internal site of a through graph still leaves every component there reaching an end, by using the appropriate part of an original through path. Its two ends remain joined outside it. Deleting the hub leaves the arms connected to the rail. Deleting a station leaves its arm attached to the hub and the rest connected. A cut inside the rail is bridged through the hub. The order of X is at most \(|G_i|+|G_j|+t\), the number of low sites at most \(2U+t\), and it is an actual subgraph of the host.

The distance from i to z in X is exactly \(d_i\), and that from j to z is \(\min(d_j,t+d_i)\ge d_i\). Thus any path from i to z in X with all internal sites strictly within distance \(d_i\) of z is wholly in \(G_i\). In particular for \(0<\epsilon<1/1000\), whenever
\[
                 d_i\ge B_\epsilon
                    (2U+t+(|G_i|+|G_j|+t)^{1/(2+s)})
\]
we have
\[
            [(1+\epsilon)d_i,(2-\epsilon)d_i]_{\mathbb Z}
                                                     \subseteq A_i       \tag{2}
\]
by the cited theorem with a suitable constant \(B_\epsilon\). Only the resulting paths in \(G_i\) are retained. They use no interior of any other station. The distance guard also explains why one cannot get the conclusion for the largest cost in a group simply by reversing i and j.

## 3. A finite test at the endpoint of factor two

Consider any list satisfying (2) with \(d_i\le C m\) and \(d_i\ge D_0\ge20/\epsilon\). Then the list has size at most
\[
                           O_C(\epsilon m +m/(\epsilon D_0)).           \tag{3}
\]
This estimate is on a single true hub and uses only the independence and dyadic restrictions of the arms. For a menu \(A_i\), call a price x certified if some y of this same menu gives dyadic \(x+y\), including \(y=x\). Count just certified prices through \(2Cm\). For \(i<j\), equality \(i+x=j+x'\) would permit the partner of x at i and \(x'\) at j on a genuine dyadic cycle. Thus this signed image is injective and there are at most \((1+2C)m+1\) such prices in all.

If a dyadic \(D'\) lies in \([(1+2\epsilon)d_i,(2-2\epsilon)d_i]\), reflecting the whole radius-\(\epsilon d_i\) neighborhood of \(D'\) at its center gives at least \(\epsilon d_i\) certified integers from (2). The cost of these stations is \(O_C(m/(\epsilon D_0))\). On every remaining station there is a power \(P_i\) with
\[
                           |d_i/P_i-1|\le 3\epsilon .
\]
Indeed take the first power not below \((1+2\epsilon)d_i\). By the failed test this exceeds \((2-2\epsilon)d_i\). Its half works. Thus at each such station
\[
                 [(1+8\epsilon)P_i,(2-8\epsilon)P_i]_{\mathbb Z}
                                                           \subseteq A_i .
\]

Take i with greatest remaining \(P_i=P\). No other remaining start can be at distance t in
\[
                               [30\epsilon P,\ P/4].
\]
If \(P_j=P\), the two intervals and t include \(4P\). If \(P_j<P\), then \(P_j\le P/2\), and they include \(2P\). Explicitly the upper end of the summed intervals is at least \((2-8\epsilon)(P+P_j)+t-2\), and the lower end is at most \((1+8\epsilon)(P+P_j)+t+2\). These contain the indicated targets respectively, since \(P\ge10/\epsilon\). Every intervening integer is attained by the two independent price choices.

Remove i and all other remaining sites within \(P/4\) and repeat in decreasing order of P. Each removal costs at most \(60\epsilon P+1\) sites. Intervals of radius \(P/8\) about the chosen centers are disjoint, and the sum of P is \(O_C(m)\) since the centers are in \([0,m]\) and the largest P is \(O_C(m)\). This gives (3) across **all powers together**.

## 4. Paying for one companion per candidate

The through graphs have total order at most \(n+|S|\), since only z repeats. Omit sites of order greater than \(C_\rho n/m\), costing at most \(\rho m/4\) sites for a suitable \(C_\rho\). Choose \(\epsilon\) sufficiently small and \(D_0\) sufficiently large in (3) to make its right side at most \(\rho m/4\). Partition the rail into intervals of a fixed \(l\ge 8/\rho+1\) positions. From each nonempty interval set aside one remaining station with largest \(d_j\), at a total cost at most \(\rho m/4\) for large m. Use it separately as companion for each of the others there. At each station above a sufficiently large constant times \(1+U+(n/m)^{1/(2+s)}\), the condition of §2 holds with \(t\le l\) and \(d_i\ge D_0\), so (2) holds. By (3) they cost at most \(\rho m/4\). This proves (1), absorbing bounded m into the constant.

## 5. The common-power obstruction

Use the [station prefix theorem](shared_vine_prefix.md#5-a-real-approach-estimate-without-exactness) at any sublinear headroom W and fixed relative gap in either terminal or cycle prices. Keep the actual fixed approach of length \(u_i\), followed by the whole through core of the true last decoration \(E_i\) to the fixed real hub. This has low count at most \(u_i+O(1)\). In fact away from its ends that decoration has at most one bivalent before passage to the through core, and every hanging part removed at a joint must contain that spare off its joint, by strict comparison after restoring the joint and possibly pruning a leaf. These through graphs have the disjointness of §1. Since their prices are at most m, the result at fixed small \(\rho\) gives a positive-density further list with
\[
            \boxed{\displaystyle
           \min(u_i+\mathcal L(E_i))\ll
                    m^{3/4}+\sqrt{m W}+(n/m)^{1/(2+s)}.}          \tag{4}
\]
The implicit constant here uses the original gap fraction and the stated two-sphere inputs. In particular under those inputs, without adding the separate signed estimate of the common-power proof, a positive lower ratio of these minima to m on a fixed positive fraction of stations forces
\[
                                  n\gtrsim m^{3+s}.
\]
If \(n=o(m^{3+s})\), take the same fixed \(\rho\) as above to get \(o(m)\) prices on the retained list. This is an order requirement in the large-minimum branch. The signed estimate already gives a qualitative \(o(m)\) conclusion regardless of order, but without the explicit rate of (4).

The approach lengths remain part of the actual prices throughout. The two-sphere theorem is used only inside the real two-arm graph. In particular (4) does not depend on a completeness comparison at a folded label.

## 6. The third middle child at the smaller price threshold

With the independent [three-child factor-two proof](expander_sphere_middle.md#1-statement-and-the-inductive-guard), one may replace \((n/m)^{1/(2+s)}\) in (1) and (4) by
\[
                   T(n/m),\qquad
              T(v)=v^{2/(q+2)}\ln^{(4q-2)/(q+2)}(2v).
\]
This extension uses that separate inductive result under its stated inputs. Its \(\delta=0\) version also works. Indeed use the same actual graph X of §2 with the rail length t bounded as in §4. Apply the three-child theorem to \(J=G_i\), which is induced **in X**, with only possible missing X incidences at i and z. Each of those has intrinsic distance \(d_i\) from the opposite end, so its guard holds. Thus (2) follows directly at
\[
                   d_i\ge B_\epsilon(2U+t+T(|G_i|+|G_j|+t)).
\]
No comparison between \(d_i,d_j\) is needed in this step. The size selection and §3 are unchanged, and \(T(C_\rho n/m+l)=O_{\rho,l}(T(n/m))\). In this case a positive lower ratio of the minima to m on a linear list would require
\[
                       n\gtrsim m^{2+q/2}/\ln^{2q-1}(2m).
\]
For the inversion, if \(n/m\ge m^{1+q/2}\) there is nothing to show. Otherwise \(\ln(2n/m)=O_q(\ln(2m))\) and the formula follows by raising the bound \(T(n/m)\gtrsim m\) to the power \(1+q/2\). The order exponent is strictly above three at \(\delta>0\).

[Finite checks](shared_short_fan_check.py) and [receipt](shared_short_fan_check.txt) verify 500 actual two-chain graphs, 1,104 dyadic overlap bounds and 10,000 single-menu phase tests. They do not certify the interval-generation inputs.
